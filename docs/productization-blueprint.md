# AI Software Factory 产品化蓝图

## 1. 产品定义

AI Software Factory 是面向软件研发全过程的智能生产平台。平台将传统依赖人工完成的复杂知识工作，抽象为可编排、可复用、可追溯、可度量、可持续优化的智能流水线。

它不是简单的代码生成工具，而是研发生产方式的基础设施。

## 2. 产品边界

### 应该做

- 需求分析标准化
- PRD 生成与质量检查
- 技术方案生成与评审
- 任务拆解与排期建议
- 代码生成、修改、重构建议
- 单元测试和集成测试生成
- AI Code Review
- 安全和合规检查
- 发布说明和交付文档生成
- 人工审批和审计留痕
- 研发知识资产沉淀

### 第一阶段不建议做

- 自动合并生产代码
- 自动改生产数据库
- 自动发布生产环境
- 替代企业权限体系
- 替代项目管理系统

第一阶段应该坚持人机协同，AI 做基础工作，人负责关键判断和最终责任。

## 3. 企业级平台能力地图

```text
入口层
  - Web Console
  - CLI
  - IDE 插件
  - Git MR/PR Bot
  - 企业 IM Bot

控制层
  - Requirement 管理
  - Workflow 编排
  - Human Gate 审批
  - Quality Gate 管控
  - Run Log 追踪
  - Metrics 度量

Agent 层
  - Requirement Agent
  - Product Agent
  - Architect Agent
  - Task Agent
  - Coding Agent
  - Test Agent
  - Review Agent
  - Security Agent
  - Docs Agent

工具层
  - GitLab/GitHub
  - Jira/禅道
  - Jenkins/GitHub Actions/GitLab CI
  - SonarQube
  - 制品库
  - 知识库
  - 模型网关

资产层
  - 需求资产
  - 产品资产
  - 架构资产
  - 代码资产
  - 测试资产
  - Review 资产
  - 发布资产
  - 决策记录

治理层
  - RBAC
  - 审计日志
  - 密钥管理
  - 数据分级
  - 模型调用治理
  - 安全策略
```

## 4. 产品化核心原则

### 原则一：研发过程必须资产化

所有过程产物都要进入可版本化、可追溯、可复用的资产库。

### 原则二：Agent 输出必须结构化

Agent 不能只给一段自然语言回答，而要输出符合模板和 Schema 的交付物。

### 原则三：每一步必须有质量门禁

从文档完整性到测试覆盖、安全风险、业务验收，逐层控制。

### 原则四：关键节点必须保留人工审批

PRD 通过、技术方案通过、代码合并、生产发布都必须有人工 Gate。

### 原则五：平台必须持续学习

每次缺陷、Review、测试失败、上线问题都要回流为知识资产，优化下一次生成。
