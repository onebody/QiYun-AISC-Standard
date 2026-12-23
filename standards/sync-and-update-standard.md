# 更新与同步标准

> 文档编号：STD-005 | 版本：1.0.0 | 层级：CORE

## 1. 三层结构

| 层 | 位置 | 内容 | 变更权限 |
| --- | --- | --- | --- |
| CORE | 本仓库 `governance/ standards/ organization/ agents/ prompts/ protocols/ workflows/ templates/ schemas/` | 统一公共标准 | 仅标准维护者，走变更控制 |
| PLATFORM | `platforms/workbuddy/`、`platforms/trae/`、`platforms/qoder/` | 平台专属适配 | 平台适配维护者，不得修改 CORE |
| LOCAL | 各项目工作区内本地配置 | 项目自定义规则与覆盖 | 项目负责人，只能收紧不能放宽 |

边界规则：

1. CORE 不得包含任何平台专属 API、路径、文件格式或平台名假设（平台名仅可在定位性说明中出现）。
2. PLATFORM 只能引用 CORE 并追加适配，不得改写 CORE 条目；发现 CORE 缺陷应走变更控制，不得在本层绕过。
3. LOCAL 可追加更严格约束；与 CORE 冲突时以 CORE 为准（安全条款优先）。

## 2. 同步来源与锁定

- 唯一同步来源：公共仓库的**发布标签（Release / tag）**。
- 初始化与更新时必须记录（见 `standards/versioning-standard.md` 第 3 节）：公共仓库地址、Release 版本、Git Commit、本地适配版本。
- 禁止默认跟随不稳定分支；禁止从本地未提交工作区同步。

## 3. 更新判定（是否需平台重新初始化）

| 变更级别 | 平台处理 | 是否需重新初始化 | 是否需迁移 |
| --- | --- | --- | --- |
| PATCH | 拉取新标签，替换引用文件，重跑验收测试 | 否 | 否 |
| MINOR | 同步 CORE 与平台适配，更新提示词与角色清单，重跑验收测试 | 否（新增角色可按需创建实例） | 否 |
| MAJOR | 按平台 update-guide 执行迁移步骤，重新核对角色/提示词/权限配置，必要时重新初始化 | 是 | 是 |

平台无需重新初始化的判断依据以 `CHANGELOG.md` 的"是否需要平台重新初始化"字段为准。

## 4. 同步流程

```
1) 确认目标版本（带标签的 Release）
2) 记录当前已锁定的 core_release / core_commit / adapter_version
3) 按平台 update-guide 拉取并校验目标版本
4) 校验 core_version_required 兼容区间
5) 同步 CORE 引用文件与平台适配文件
6) 对平台内已配置的 Agent 提示词、角色清单、项目规则、权限做差异比对
7) 运行平台验收测试（platforms/<platform>/acceptance-test.md）
8) 更新本地初始化记录与版本锁定字段
9) 通知 CTO 完成同步，必要时通知 CEO（MAJOR 或影响权限）
```

## 5. 冲突与回滚

- 同步过程中发现本地 LOCAL 配置与目标版本冲突：保留本地配置副本，按 CORE 优先裁决，冲突项记录并上报 CTO。
- 同步失败或验收测试失败：回滚到前一锁定版本（Git checkout 前一标签 / 恢复备份），重新校验。
- 回滚后必须记录回滚原因与证据。

## 6. 多平台一致性

- 三个平台必须锁定同一个 CORE 版本，差异仅允许在 PLATFORM 层。
- 每季度或在 CORE 新版本发布后，CTO 核对三平台锁定版本是否一致，并记录核对结果。
- 平台适配未验证项（`TO_VERIFY`）变更时，必须在平台能力清单中同步标记与说明。
