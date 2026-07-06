# AI Software Factory

AI Software Factory 是一个开源的 AI 原生软件工程框架。

项目目标是将软件研发过程中的需求分析、产品设计、架构设计、任务拆解、编码、测试、评审、发布和持续改进，抽象为可编排、可复用、可度量、可持续优化的智能流水线。

## 项目定位

AI Software Factory 不是单点 AI Coding 插件，而是面向软件研发全过程的产品内核。

它希望把软件研发中的知识、流程、标准、工具和交付物沉淀为工程资产，让 AI Agent 在清晰的流程、模板、质量门禁和人工确认点下参与软件生产。

## 核心能力

1. 控制平面：需求、流程、审批、质量门禁、度量看板。
2. Agent 编排：Requirement、Product、Architect、Task、Coding、Test、Review、Docs 等 Agent。
3. 工具集成：Git、Issue、CI/CD、代码扫描、制品库、知识库、模型网关。
4. 研发资产：PRD、设计、任务、测试、Review、发布说明、运行日志、决策记录。
5. 开源治理：权限、审计、安全策略、贡献规范、版本路线图。

## 快速开始

```bash
python scripts/asfctl.py init
python scripts/asfctl.py new R-0002 "Add phone verification code login"
python scripts/asfctl.py gate R-0002 --level L2
python scripts/asfctl.py status R-0002
```

## 路线图

- v0.1 Starter：基础脚手架、Prompt 模板、研发交付物模板。
- v0.2 Product Kernel：Manifest、工作流状态机、质量门禁、Agent 协议。
- v0.3 GitHub Workflow：打通 Issue 到 Pull Request 的闭环。
- v0.4 Agent Runtime：支持标准 Agent 协议和可执行工作流。
- v0.5 Web Console：需求看板、流水线状态、质量门禁和制品管理。
- v1.0 Open Platform：面向团队和组织的开放式 AI 软件工厂平台。

详情见 [ROADMAP.md](ROADMAP.md)。

## 贡献

欢迎参与贡献。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)、[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) 和 [SECURITY.md](SECURITY.md)。

## License

Apache License 2.0. See [LICENSE](LICENSE).
