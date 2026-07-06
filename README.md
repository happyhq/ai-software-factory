# AI Software Factory Product Kernel v0.2

这是一个从个人脚手架升级到企业级产品化方向的基础内核。它的目标不是做演示，而是把需求、产品、架构、开发、测试、Review、发布等软件研发知识工作沉淀为可编排、可复用、可追溯、可度量、可持续优化的智能流水线。

## 核心定位

AI Software Factory 不是 AI Coding 插件，而是企业软件研发模式升级的基础设施。

它由五层组成：

1. 产品控制层：需求、项目、流程、审批、质量门禁、度量看板
2. Agent 编排层：Requirement、Product、Architect、Task、Coding、Test、Review、Docs 等 Agent
3. 工具集成层：Git、Issue、CI/CD、代码扫描、制品库、知识库、模型网关
4. 研发资产层：PRD、设计、任务、测试、Review、发布说明、运行日志、决策记录
5. 企业治理层：权限、审计、密钥、数据隔离、安全策略、合规要求

## 快速开始

```bash
python scripts/asfctl.py init
python scripts/asfctl.py new R-0002 "用户登录支持手机号验证码"
python scripts/asfctl.py gate R-0002 --level L2
python scripts/asfctl.py status R-0002
```

## 建议的产品化路径

v0.1：文件化脚手架，已完成

v0.2：产品内核，加入工作流状态、制品 Manifest、分级质量门禁、审计日志、追溯关系

v0.3：接入真实代码仓库，完成需求到 MR 的闭环

v0.4：接入 GitLab/Jenkins/Sonar/制品库，形成工程质量闭环

v0.5：增加 Web Console，支持任务看板、人工审批、流水线可视化

v1.0：企业级多团队试点，支持 RBAC、审计、模型网关、知识资产沉淀、指标看板

## 当前包的重点

这个版本重点解决企业化的底座问题：

- 每个需求都有独立 Manifest
- 每个研发交付物都有固定模板和状态
- 每次流水线执行都有 Run Log
- 质量门禁从文档齐全升级为 L0-L5 分级体系
- 人工审批点被显式记录
- 所有交付物可追溯到需求、任务、代码和测试

## 目录说明

```text
configs/          企业级流水线和质量门禁配置
schemas/          研发资产、运行记录、审批记录的数据结构
scripts/          asfctl 命令行工具
prompts/          企业级 Agent 协议和质量审查 Prompt
templates/        标准研发交付物模板
docs/             产品化蓝图、架构、质量、治理、实施路径
api/              平台化 API 草案
infra/            本地和企业部署骨架
artifacts/        需求和研发资产输出目录
.asf/             运行状态、审计日志、流水线记录
```
