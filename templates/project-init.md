# 项目初始化与版本锁定记录模板

> 模板编号：TPL-010 | 版本：1.0.0 | 层级：CORE

## 1. 版本锁定（平台初始化必填）

| 字段 | 值 |
| --- | --- |
| `platform` | workbuddy / trae / qoder |
| `core_repo_url` | 公共仓库地址（真实 URL 或本地路径） |
| `core_release` | 发布标签，如 `v1.0.0` |
| `core_commit` | 该标签对应的 40 位 Git Commit |
| `adapter_version` | 平台适配版本，须与 `platforms/<platform>/platform.yaml` 的 `adapter_version` 一致 |
| `core_version_tested` | 适配已测试的 CORE 版本 |
| `initialized_at` | ISO 8601 |
| `initialized_by` | 操作员 Agent/人 |
| `sync_policy` | released-tag-only（禁止跟随不稳定分支） |

## 2. 平台验收测试

| 检查项 | 结果 | 证据 |
| --- | --- | --- |
| 初始化提示词装配 | PASS/FAIL | ... |
| 管理角色配置 | ... | ... |
| 专业角色配置 | ... | ... |
| 项目规则配置 | ... | ... |
| 工具权限配置 | ... | ... |
| 验收测试（`platforms/<platform>/acceptance-test.md`） | ... | ... |

## 3. 本地规则覆盖（LOCAL）

| 项目 | 内容 | 是否收紧 CORE |
| --- | --- | --- |
| ... | ... | 是/否 |

> 注意：LOCAL 只能收紧强制约束，不得放宽；安全条款不可被覆盖。

## 4. 初始化结论

- 结论：`PASS` / `CONDITIONAL PASS` / `FAIL`
- 未验证项（TO_VERIFY）：...
- 决策与备注：...
