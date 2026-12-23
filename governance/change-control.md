# 变更控制规范

> 文档编号：GOV-008 | 版本：1.0.0 | 层级：CORE

## 1. 适用范围

适用于对 CORE 标准仓库（本仓库）、PLATFORM 适配层、以及各项目代码库的变更。变更包括规则修改、角色定义变更、协议字段变更、流程调整、依赖与配置变更。

## 2. 变更分类

| 类型 | 说明 | 版本影响 | 审批 |
| --- | --- | --- | --- |
| BREAKING | 删除/重命名必需字段、状态、角色 ID，改变强制流程 | MAJOR | CTO + CEO 知会 |
| FEATURE | 新增字段（可选）、新增角色/工作流/平台适配 | MINOR | CTO |
| FIX / DOC | 文案修正、示例修正、非语义修改 | PATCH | CTO |

## 3. 变更流程

1. 提交变更申请（描述原因、涉及文件、兼容性影响、是否需平台重新初始化）。
2. 影响性评估：是否破坏现有任务单/Agent/平台适配；是否需要迁移说明。
3. 审批：按上表级别；安全条款变更必须 Security Officer 会审。
4. 实施：按 `standards/versioning-standard.md` 更新 `VERSION`、`CHANGELOG.md`、`MANIFEST.json`，涉及平台适配时同步更新 `platforms/<platform>/platform.yaml`。
5. 校验：运行 `python3 validation/validate.py` 必须通过。
6. 发布标签：`vX.Y.Z`；平台适配在更新说明中声明"是否需要重新初始化"。

## 4. 兼容性承诺

- MINOR 与 PATCH 变更不得破坏已有的 QATP 任务单结构与已注册 Agent ID。
- 删除/重命名必需字段、状态值或角色 ID 必须提升 MAJOR，并提供迁移步骤。
- 新增状态或必填字段时必须同步更新：`schemas/`、`protocols/`、`workflows/`、`templates/`、校验脚本。

## 5. 回滚

- 标准仓库变更通过 Git 回退到上一版本标签；已初始化平台按 `platforms/<platform>/update-guide.md` 的回滚步骤处理。
- 回滚后必须重新运行校验并记录结果。

## 6. 变更记录要求

每次发布必须记录：变更版本、变更时间、变更原因、变更文件、兼容性影响、是否需要平台重新初始化。详见 `CHANGELOG.md` 与 `standards/versioning-standard.md`。
