# WorkBuddy 更新流程

> 文档编号：PLT-WB-010 | 版本：1.0.0 | 层级：PLATFORM | 同步通道：released-tag-only

## 1. 更新判定

| CORE 变更级别 | 是否需重新初始化 | 处理 |
| --- | --- | --- |
| PATCH | 否 | 拉取新标签，替换引用文件，重跑验收测试 |
| MINOR | 否（新增角色可另行实例化） | 同步 CORE 与平台适配，更新角色清单与提示词，重跑验收测试 |
| MAJOR | 是（按 CORE 迁移说明） | 按迁移步骤执行，必要时重新初始化 |

以 `CHANGELOG.md` 的"是否需要平台重新初始化"字段为准。

## 2. 更新前

1. 记录当前锁定值：`core_release`、`core_commit`、`adapter_version`、`core_version_tested`（来自项目初始化记录）。
2. 确认目标版本满足 `platforms/workbuddy/platform.yaml` 的 `core_version_required`（如 `>=1.0.0 <2.0.0`）。
3. 备份当前本地规则与项目台账（`git` 或文件副本）。

## 3. 更新步骤

1. `git fetch --tags` 并检出目标标签（禁止检出未打标签的开发分支）。
2. 运行 `python3 validation/validate.py` 确认目标版本自身通过校验。
3. 对照 `CHANGELOG.md` 与 CORE 变更的 `prompt_ref`：更新平台实例内引用的提示词与角色定义（按 `agent-config-guide.md` 装配格式重新生成）。
4. 对照 `capabilities.md`：新版本是否新增 `TO_VERIFY` 项或状态变化；更新平台侧权限/规则配置。
5. 重跑 `acceptance-test.md` 全部必测项。
6. 更新项目初始化记录中的版本锁定字段（`core_release`、`core_commit`、`adapter_version`、`core_version_tested`）。
7. 如需平台重新初始化：按 `init-guide.md` 重新执行并记录。

## 4. 冲突处理

- 本地规则（LOCAL）与目标版本冲突：以 CORE 为准，保留本地副本，记录冲突项并上报 CTO。
- 平台适配说明与 CORE 冲突：以 CORE 为准，同时提交 CORE 侧修正请求（走变更控制），不得在平台层绕过。

## 5. 回滚

1. 回到上一锁定标签与上一 `adapter_version`。
2. 恢复备份的本地规则与配置文件。
3. 重跑验收测试并记录。
4. 将回滚原因与证据写入更新记录，通知 CTO。

## 6. 记录要求

更新完成后必须记录：旧/新 Release、旧/新 Commit、`adapter_version`、验收测试结果、是否重新初始化、冲突与回滚情况。
