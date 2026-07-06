# 从 starter 升级到 product kernel

你当前已经可以生成 `01_requirement.md` 到 `07_release_note.md`，并通过基础 Gate。这一步证明文件化流程已经打通。

下一步不要继续堆 Demo，而要升级成产品内核。

## 一、当前 Gate 的定位

你现在看到的结果：

```text
Gate result: PASS with possible warnings
```

说明的是：

- 文件已经生成
- 基础目录结构正确
- 最低限度的文档闭环存在

但它还不是企业级质量门禁，因为还缺少：

- 内容质量评分
- 需求到任务的追溯
- 任务到代码的追溯
- 测试结果绑定
- 安全风险检查
- 人工审批记录
- 审计日志
- 质量指标沉淀

## 二、推荐升级方式

把原来的 `outputs/R-0002/` 迁移为：

```text
artifacts/R-0002/
├── manifest.json
├── 01_requirement.md
├── 02_prd.md
├── 03_tech_design.md
├── 04_tasks.md
├── 05_test_plan.md
├── 06_review.md
├── 07_release_note.md
├── 08_security_review.md
├── 09_acceptance.md
└── runs/
```

其中 `manifest.json` 是企业级产品化的核心，它记录：

- 需求状态
- 当前阶段
- 交付物清单
- 质量门禁结果
- 人工审批记录
- 运行日志
- 风险和问题
- 关联代码分支、MR、CI 结果

## 三、迁移命令

如果你使用本包，可以先初始化：

```bash
python scripts/asfctl.py init
python scripts/asfctl.py new R-0002 "用户登录支持手机号验证码"
```

再把原 `outputs/R-0002/*.md` 拷贝到 `artifacts/R-0002/` 下，然后执行：

```bash
python scripts/asfctl.py gate R-0002 --level L2
python scripts/asfctl.py status R-0002
```

## 四、升级后的目标

从：

```text
文档生成 + 文件是否存在
```

升级为：

```text
流程状态 + 资产管理 + 质量门禁 + 审批留痕 + 工程验证 + 数据度量
```
