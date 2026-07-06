#!/usr/bin/env python3
"""
ASFCTL - AI Software Factory product kernel CLI.

仅依赖 Python 标准库，适合在个人、CI、企业内网环境中直接运行。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path.cwd()
ASF_DIR = ROOT / ".asf"
ARTIFACTS_DIR = ROOT / "artifacts"
TEMPLATES_DIR = ROOT / "templates"

REQUIRED_L0_FILES = [
    "01_requirement.md",
    "02_prd.md",
    "03_tech_design.md",
    "04_tasks.md",
    "05_test_plan.md",
    "06_review.md",
    "07_release_note.md",
]

OPTIONAL_PRODUCT_FILES = [
    "08_security_review.md",
    "09_acceptance.md",
]

REQUIRED_L1_SECTIONS = ["背景", "目标", "范围", "验收标准", "风险", "待确认问题"]

STAGE_ORDER = ["requirement", "product", "architecture", "tasks", "coding", "testing", "review", "release"]


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def load_json(path: Path, default: Any = None) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def append_audit(event: Dict[str, Any]) -> None:
    ASF_DIR.mkdir(exist_ok=True)
    event = {"time": now(), **event}
    with (ASF_DIR / "audit.log").open("a", encoding="utf-8") as f:
        f.write(json.dumps(event, ensure_ascii=False) + "\n")


def render_template(text: str, req_id: str, title: str) -> str:
    return text.replace("{{REQ_ID}}", req_id).replace("{{TITLE}}", title)


def requirement_dir(req_id: str) -> Path:
    return ARTIFACTS_DIR / req_id


def manifest_path(req_id: str) -> Path:
    return requirement_dir(req_id) / "manifest.json"


def load_manifest(req_id: str) -> Dict[str, Any]:
    path = manifest_path(req_id)
    if not path.exists():
        raise SystemExit(f"manifest not found: {path}")
    return load_json(path)


def save_manifest(req_id: str, manifest: Dict[str, Any]) -> None:
    manifest["updated_at"] = now()
    write_json(manifest_path(req_id), manifest)


def cmd_init(args: argparse.Namespace) -> None:
    ASF_DIR.mkdir(exist_ok=True)
    ARTIFACTS_DIR.mkdir(exist_ok=True)
    state = {
        "product": "AI Software Factory",
        "version": "0.2",
        "initialized_at": now(),
        "policy": {
            "auto_merge": False,
            "auto_deploy_production": False,
            "human_gate_required": ["prd", "architecture", "merge", "release"],
        },
    }
    write_json(ASF_DIR / "state.json", state)
    append_audit({"event": "init", "actor": args.by})
    print("[OK] ASF product kernel initialized")


def cmd_new(args: argparse.Namespace) -> None:
    req_id = args.requirement_id
    title = args.title
    rdir = requirement_dir(req_id)
    rdir.mkdir(parents=True, exist_ok=True)
    (rdir / "runs").mkdir(exist_ok=True)

    for name in REQUIRED_L0_FILES + OPTIONAL_PRODUCT_FILES:
        template_path = TEMPLATES_DIR / name
        target = rdir / name
        if template_path.exists() and not target.exists():
            target.write_text(render_template(template_path.read_text(encoding="utf-8"), req_id, title), encoding="utf-8")

    manifest = {
        "requirement_id": req_id,
        "title": title,
        "status": "draft",
        "current_stage": "requirement",
        "owner": args.by,
        "created_at": now(),
        "updated_at": now(),
        "artifacts": [
            {"type": name.split("_", 1)[-1].replace(".md", ""), "path": name, "status": "draft", "version": "0.1"}
            for name in REQUIRED_L0_FILES + OPTIONAL_PRODUCT_FILES
        ],
        "approvals": [],
        "quality_gates": [],
        "runs": [],
        "links": {"issue": None, "branch": None, "merge_request": None, "ci": None},
        "risks": [],
    }
    save_manifest(req_id, manifest)
    append_audit({"event": "new_requirement", "requirement_id": req_id, "title": title, "actor": args.by})
    print(f"[OK] created {req_id}: {title}")
    print(f"     path: {rdir}")


def check_file_non_empty(path: Path) -> Tuple[bool, str]:
    if not path.exists():
        return False, "missing"
    text = path.read_text(encoding="utf-8", errors="ignore").strip()
    if len(text) < 80:
        return False, "too_short"
    return True, "ok"


def contains_section(text: str, section: str) -> bool:
    return bool(re.search(rf"^#+\s*.*{re.escape(section)}", text, flags=re.M))


def run_gate(req_id: str, level: str) -> Dict[str, Any]:
    rdir = requirement_dir(req_id)
    result = {
        "gate_id": f"GATE-{req_id}-{now()}",
        "requirement_id": req_id,
        "level": level,
        "result": "PASS",
        "score": 100,
        "checks": [],
        "warnings": [],
        "blockers": [],
        "created_at": now(),
    }

    def add_check(name: str, status: str, message: str):
        result["checks"].append({"name": name, "status": status, "message": message})
        if status == "WARN":
            result["warnings"].append(message)
        if status == "BLOCK":
            result["blockers"].append(message)

    # L0：制品完整性
    for fname in REQUIRED_L0_FILES:
        ok, reason = check_file_non_empty(rdir / fname)
        add_check(f"L0:{fname}", "PASS" if ok else "BLOCK", reason)

    # L1：结构规范性
    if level in ["L1", "L2", "L3", "L4", "L5"]:
        for fname in ["01_requirement.md", "02_prd.md", "03_tech_design.md"]:
            p = rdir / fname
            text = p.read_text(encoding="utf-8", errors="ignore") if p.exists() else ""
            for section in REQUIRED_L1_SECTIONS:
                if contains_section(text, section):
                    add_check(f"L1:{fname}:{section}", "PASS", "section_found")
                else:
                    add_check(f"L1:{fname}:{section}", "WARN", f"{fname} missing section: {section}")

    # L2：追溯完整性
    if level in ["L2", "L3", "L4", "L5"]:
        all_text = ""
        for fname in REQUIRED_L0_FILES:
            p = rdir / fname
            if p.exists():
                all_text += "\n" + p.read_text(encoding="utf-8", errors="ignore")
        for pattern, desc in [(req_id, "requirement_id"), (r"T-\d+", "task_id"), (r"TC-\d+", "test_case_id")]:
            found = re.search(pattern, all_text) if pattern.startswith("T-") or pattern.startswith("TC-") else (pattern in all_text)
            add_check(f"L2:{desc}", "PASS" if found else "WARN", "trace_found" if found else f"trace missing: {desc}")

    # L3：工程验证
    if level in ["L3", "L4", "L5"]:
        ci_report = rdir / "ci_report.json"
        if ci_report.exists():
            ci = load_json(ci_report, {})
            status = ci.get("status", "unknown")
            add_check("L3:ci_report", "PASS" if status == "passed" else "BLOCK", f"ci status: {status}")
        else:
            add_check("L3:ci_report", "BLOCK", "ci_report.json missing")

    # L4：安全合规
    if level in ["L4", "L5"]:
        sec = rdir / "08_security_review.md"
        ok, reason = check_file_non_empty(sec)
        add_check("L4:security_review", "PASS" if ok else "BLOCK", reason)
        if sec.exists():
            text = sec.read_text(encoding="utf-8", errors="ignore")
            blocked_keywords = ["CRITICAL 未解决", "HIGH 未解决", "高危未解决", "密钥泄露未处理"]
            for kw in blocked_keywords:
                if kw in text:
                    add_check(f"L4:block_keyword:{kw}", "BLOCK", kw)

    # L5：业务验收
    if level == "L5":
        acc = rdir / "09_acceptance.md"
        ok, reason = check_file_non_empty(acc)
        add_check("L5:acceptance", "PASS" if ok else "BLOCK", reason)
        manifest = load_json(manifest_path(req_id), {})
        approvals = manifest.get("approvals", [])
        release_approved = any(a.get("stage") == "release" and a.get("decision") == "approved" for a in approvals)
        add_check("L5:release_approval", "PASS" if release_approved else "BLOCK", "release approved" if release_approved else "release approval missing")

    if result["blockers"]:
        result["result"] = "BLOCKED"
    elif result["warnings"]:
        result["result"] = "PASS_WITH_WARNINGS"
    else:
        result["result"] = "PASS"

    result["score"] = max(0, 100 - 10 * len(result["warnings"]) - 25 * len(result["blockers"]))
    return result


def cmd_gate(args: argparse.Namespace) -> None:
    req_id = args.requirement_id
    manifest = load_manifest(req_id)
    gate_result = run_gate(req_id, args.level.upper())
    manifest.setdefault("quality_gates", []).append(gate_result)
    save_manifest(req_id, manifest)
    append_audit({"event": "quality_gate", "requirement_id": req_id, "level": args.level.upper(), "result": gate_result["result"], "actor": args.by})

    print(f"Quality Gate for {req_id} [{args.level.upper()}]")
    for check in gate_result["checks"]:
        mark = {"PASS": "[OK]", "WARN": "[WARN]", "BLOCK": "[BLOCK]"}.get(check["status"], "[?]")
        print(f"{mark} {check['name']} - {check['message']}")
    print(f"Gate result: {gate_result['result']} score={gate_result['score']}")
    if gate_result["result"] == "BLOCKED":
        sys.exit(2)


def cmd_status(args: argparse.Namespace) -> None:
    req_id = args.requirement_id
    manifest = load_manifest(req_id)
    print(f"Requirement: {manifest['requirement_id']} {manifest['title']}")
    print(f"Status:      {manifest['status']}")
    print(f"Stage:       {manifest['current_stage']}")
    print(f"Owner:       {manifest.get('owner')}")
    print("Artifacts:")
    for a in manifest.get("artifacts", []):
        path = requirement_dir(req_id) / a.get("path", "")
        ok = "OK" if path.exists() else "MISS"
        print(f"  - {ok:4} {a.get('path')} [{a.get('status')}]")
    print("Quality Gates:")
    for g in manifest.get("quality_gates", [])[-5:]:
        print(f"  - {g.get('level')} {g.get('result')} score={g.get('score')} at {g.get('created_at')}")
    print("Approvals:")
    for a in manifest.get("approvals", []):
        print(f"  - {a.get('stage')} {a.get('decision')} by {a.get('approver')} at {a.get('created_at')}")


def cmd_approve(args: argparse.Namespace) -> None:
    req_id = args.requirement_id
    manifest = load_manifest(req_id)
    approval = {
        "approval_id": f"APR-{req_id}-{now()}",
        "stage": args.stage,
        "approver": args.by,
        "decision": args.decision,
        "comment": args.comment or "",
        "created_at": now(),
    }
    manifest.setdefault("approvals", []).append(approval)
    if args.decision == "approved":
        manifest["status"] = "in_progress"
        if args.stage in STAGE_ORDER:
            idx = STAGE_ORDER.index(args.stage)
            manifest["current_stage"] = STAGE_ORDER[min(idx + 1, len(STAGE_ORDER) - 1)]
    elif args.decision == "rejected":
        manifest["status"] = "blocked"
    save_manifest(req_id, manifest)
    append_audit({"event": "approval", "requirement_id": req_id, "stage": args.stage, "decision": args.decision, "actor": args.by})
    print(f"[OK] approval recorded: {args.stage} {args.decision} by {args.by}")


def cmd_trace(args: argparse.Namespace) -> None:
    req_id = args.requirement_id
    rdir = requirement_dir(req_id)
    print(f"Trace for {req_id}")
    patterns = {
        "features": rf"{re.escape(req_id)}-F\d+",
        "stories": r"US-\d+",
        "tasks": r"T-\d+",
        "tests": r"TC-\d+",
        "security": r"SEC-\d+",
    }
    for name, pat in patterns.items():
        found = set()
        for p in rdir.glob("*.md"):
            text = p.read_text(encoding="utf-8", errors="ignore")
            for m in re.findall(pat, text):
                found.add(m)
        print(f"  {name}: {', '.join(sorted(found)) if found else 'NONE'}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="AI Software Factory product kernel CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("init", help="initialize ASF product kernel")
    p.add_argument("--by", default="local")
    p.set_defaults(func=cmd_init)

    p = sub.add_parser("new", help="create requirement artifacts")
    p.add_argument("requirement_id")
    p.add_argument("title")
    p.add_argument("--by", default="local")
    p.set_defaults(func=cmd_new)

    p = sub.add_parser("gate", help="run quality gate")
    p.add_argument("requirement_id")
    p.add_argument("--level", default="L0", choices=["L0", "L1", "L2", "L3", "L4", "L5", "l0", "l1", "l2", "l3", "l4", "l5"])
    p.add_argument("--by", default="local")
    p.set_defaults(func=cmd_gate)

    p = sub.add_parser("status", help="show requirement status")
    p.add_argument("requirement_id")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("approve", help="record human approval")
    p.add_argument("requirement_id")
    p.add_argument("stage")
    p.add_argument("--decision", default="approved", choices=["approved", "rejected", "changes_requested"])
    p.add_argument("--by", default="local")
    p.add_argument("--comment", default="")
    p.set_defaults(func=cmd_approve)

    p = sub.add_parser("trace", help="show simple traceability map")
    p.add_argument("requirement_id")
    p.set_defaults(func=cmd_trace)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
