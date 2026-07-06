# 企业级总体架构

## 1. 总体架构

```text
┌─────────────────────────────────────────────┐
│                  Web Console                 │
│  需求入口 / 流水线看板 / 审批 / 指标 / 审计     │
└─────────────────────────────────────────────┘
                      │
┌─────────────────────────────────────────────┐
│                API Gateway / BFF             │
└─────────────────────────────────────────────┘
                      │
┌─────────────────────────────────────────────┐
│                Control Plane                 │
│ Requirement / Workflow / Gate / Approval     │
└─────────────────────────────────────────────┘
          │             │              │
┌─────────▼──────┐ ┌────▼────────┐ ┌───▼─────────────┐
│ Agent Runtime  │ │ Tool Runtime │ │ Knowledge Layer  │
│ Prompt/Memory  │ │ Git/CI/Issue │ │ RAG/Rules/Assets │
└─────────┬──────┘ └────┬────────┘ └───┬─────────────┘
          │             │              │
┌─────────▼─────────────▼──────────────▼─────────────┐
│                   Artifact Store                    │
│ PRD / Design / Tasks / Code Diff / Tests / Reviews  │
└─────────────────────────────────────────────────────┘
                      │
┌─────────────────────────────────────────────┐
│ Governance: RBAC / Audit / Secrets / Policy │
└─────────────────────────────────────────────┘
```

## 2. 关键子系统

### 2.1 Control Plane

负责管理需求、流程状态、人工审批、质量门禁、运行日志、指标统计。

### 2.2 Agent Runtime

负责执行各类 Agent。每个 Agent 都有固定输入、输出、工具权限和质量标准。

### 2.3 Tool Runtime

负责安全调用外部工具，包括 Git、Issue、CI/CD、代码扫描、知识库、制品库。

### 2.4 Artifact Store

负责保存研发全过程资产。第一阶段可以使用 Git 文件目录，后续可升级为对象存储、数据库和向量库组合。

### 2.5 Knowledge Layer

沉淀企业研发规范、历史项目、代码模式、架构决策、缺陷经验、测试策略。

### 2.6 Governance Layer

负责权限、审计、密钥、安全策略、数据分级和模型调用治理。

## 3. 推荐技术路线

### 个人和早期团队阶段

```text
Git + Markdown + JSON Manifest + Python CLI + CI
```

优势是轻量、可控、易演示、易进入真实工程。

### 产品内核阶段

```text
FastAPI / Spring Boot + PostgreSQL + Redis + MinIO + Worker + GitLab/Jenkins 集成
```

优势是具备平台化基础。

### 企业平台阶段

```text
多租户 + RBAC + Agent Runtime + Workflow Engine + Observability + Model Gateway
```

优势是支持多团队、多项目、可治理。
