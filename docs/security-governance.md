# 安全与治理设计

## 1. 人机协同边界

第一阶段必须坚持：

- AI 可以生成 PRD，但不能自动确认业务范围
- AI 可以生成技术方案，但不能自动确认架构决策
- AI 可以生成代码，但不能自动合并主干
- AI 可以生成发布说明，但不能自动发布生产
- AI 可以发现风险，但不能替代安全负责人最终确认

## 2. 权限模型

推荐角色：

- Platform Admin：平台管理员
- Project Owner：项目负责人
- Product Owner：产品负责人
- Architect：架构负责人
- Developer：开发人员
- Tester：测试人员
- Security Reviewer：安全审查人
- Release Manager：发布负责人
- Auditor：审计人员

## 3. Agent 权限控制

每个 Agent 必须配置允许调用的工具。

示例：

```text
Requirement Agent：只能读需求和知识库
Architect Agent：只能读代码、设计规范和历史架构
Coding Agent：可以创建分支和提交代码，但不能合并主干
Review Agent：可以评论 MR，但不能批准自身生成的代码
Deploy Agent：第一阶段仅生成发布建议，不允许直接生产发布
```

## 4. 审计日志

必须记录：

- 谁发起需求
- 哪个 Agent 执行
- 使用了哪个模型
- 调用了哪些工具
- 生成了哪些交付物
- 谁做了审批
- 哪些风险被人工忽略
- 哪些代码进入了主干

## 5. 数据和密钥

- 密钥不得写入 Prompt、日志、文档
- 模型调用必须经过统一网关或统一配置
- 生产数据不得直接进入外部模型
- 敏感代码仓库必须配置访问控制
- Prompt、输出、调用日志需要分级保存
