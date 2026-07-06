# 核心数据模型

## 1. Requirement

需求是流水线的根对象。

核心字段：

- id
- title
- requester
- owner
- priority
- status
- business_goal
- scope
- created_at
- updated_at

## 2. Artifact

研发交付物是需求在不同阶段的输出。

核心字段：

- artifact_id
- requirement_id
- type
- path
- version
- status
- owner
- generated_by
- reviewed_by
- created_at
- updated_at

## 3. WorkflowRun

每一次 Agent 或流水线执行都要记录。

核心字段：

- run_id
- requirement_id
- stage
- agent
- input_artifacts
- output_artifacts
- model
- tool_calls
- status
- started_at
- ended_at
- cost
- token_usage

## 4. QualityGateResult

质量门禁结果。

核心字段：

- gate_id
- requirement_id
- level
- result
- score
- checks
- warnings
- blockers
- created_at

## 5. Approval

人工审批记录。

核心字段：

- approval_id
- requirement_id
- stage
- approver
- decision
- comment
- created_at

## 6. TraceLink

追溯关系。

核心字段：

- source_type
- source_id
- target_type
- target_id
- relation

示例：

```text
Requirement R-0002 -> PRD Feature F-001
PRD Feature F-001 -> Task T-001
Task T-001 -> Code Commit abc123
Task T-001 -> Test Case TC-001
Test Case TC-001 -> CI Run 20260706-001
```
