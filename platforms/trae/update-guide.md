# Trae Code 更新流程

> 文档编号：PLT-TRAE-010 | 版本：1.0.0 | 层级：PLATFORM | 同步通道：released-tag-only

## 1. 更新判定

| CORE 变更级别 | 是否需重新初始化 | 处理 |
| --- | --- | --- |
| PATCH | 否 | 检出目标标签，替换引用文件，重跑验收测试 |
| MINOR | 否（新增角色按需实例化） | 同步 CORE 与平台适配，更新角色清单与提示词，重跑验收测试 |
| MAJOR | 是（按 CORE 迁移说明） | 执行迁移步骤，可能重新初始化 |

以 `CHANGELOG.md` 的"是否需要平台重新初始化"字段为准。

## 2. 更新前

1. 记录当前锁定值：`core_release`、`core_commit`、`adapter_version`、`core_version_tested`。
2. 确认目标 CORE 版本满足 `platforms/trae/platform.yaml` 的 `core_version_required`（如 `>=1.0.0 <2.0.0`）。
3. 备份当前本地规则、台账与平台配置（Git 或文件副本）；确认工作区无未提交的用户修改或已备份。

## 3. 更新步骤

1. `git fetch --tags` 并检出目标标签（不得用未打标签的开发分支）。
2. 运行 `python3 validation/validate.py` 确认目标版本自验通过。
3. 依据 `CHANGELOG.md` 与 `MANIFEST.json` 差异，更新各角色实例的提示词引用（按 `agent-config-guide.md` 拼装格式）。
4. 检查 `capabilities.md` 变更，更新平台侧工具权限与规则配置。
5. 重跑 `acceptance-test.md` 必测项并记录证据。
6. 更新初始化记录中的版本锁定字段。
7. 如需重新初始化，按 `init-guide.md` 执行。

## 4. 冲突处理

- LOCAL 与 CORE 冲突：以 CORE 为准，保留本地副本并上报 CTO。
- 平台适配说明与 CORE 冲突：以 CORE 为准，向 CORE 提交修正请求，不在平台层绕过。

## 5. 回滚

1. 切回上一锁定标签与适配版本。
2. 恢复备份的本地规则与配置。
3. 重跑验收测试并记录。
4. 记录回滚原因与证据，通知 CTO。

## 6. 记录

更新后记录：旧/新 Release 与 Commit、`adapter_version`、验收结果、是否重新初始化、冲突与回滚情况。
