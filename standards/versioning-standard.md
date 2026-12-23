# 版本与变更管理标准

> 文档编号：STD-004 | 版本：1.0.0 | 层级：CORE

## 1. 语义化版本

采用 `MAJOR.MINOR.PATCH`：

- **MAJOR**：不兼容变更（删除/重命名必需字段、状态、角色 ID，改变强制流程或安全边界）。
- **MINOR**：向后兼容新增（新角色、新工作流、新平台适配、新可选字段、新文档章节）。
- **PATCH**：修正错别字、示例、非语义文档修订、校验脚本缺陷修复。

`VERSION` 文件记录当前 CORE 版本，是唯一版本源；`MANIFEST.json`、平台 `platform.yaml` 的 `core_version` 必须与其一致。

## 2. 变更记录

所有变更写入 `CHANGELOG.md`，条目必须包含：

- 变更版本（对应 `VERSION`）
- 变更时间（ISO 8601，如 `2026-12-24T00:00:00+08:00` 或日期 `2026-12-24`）
- 变更原因
- 变更文件（相对路径列表或摘要）
- 兼容性影响（breaking / non-breaking / 说明）
- 是否需要平台重新初始化（`yes` / `no` + 说明）

## 3. 配置版本锁定机制

1. 每个平台在初始化时必须记录一份"初始化记录"（模板 `templates/project-init.md` / `examples/example-init-record.yaml`）：

```yaml
platform: workbuddy            # workbuddy | trae | qoder
core_repo_url: <公共仓库地址>
core_release: v1.0.0           # Release 版本
core_commit: <40 位 Git Commit 或 tag 解析后的 commit>
adapter_version: 1.0.0         # 本地适配版本（platforms/<platform>/platform.yaml 的 adapter_version）
initialized_at: 2026-12-24T00:00:00+08:00
initialized_by: <操作员>
core_version_tested: 1.0.0
```

2. 平台初始化与更新只允许使用**已发布标签（Release）**，禁止默认跟随不稳定开发分支（`main` 未打标签、`dev`、`develop`、`feature/*` 均不得用于正式初始化）。
3. 公共仓库地址、Release 版本、Git Commit、本地适配版本四者必须记录并持久化到项目。
4. 本地适配版本与平台 `platform.yaml` 声明的 `adapter_version` 必须一致。

## 4. 版本兼容性声明

- `platforms/<platform>/platform.yaml` 中 `core_version_required` 声明兼容区间（如 `>=1.0.0 <2.0.0`）。
- 平台更新前必须校验目标 CORE 版本是否落在兼容区间内。
- 跨 MAJOR 升级必须按 `platforms/<platform>/update-guide.md` 的迁移步骤执行并重新初始化。

## 5. 标签与分支

- 发布标签格式：`vMAJOR.MINOR.PATCH`（如 `v1.0.0`）。
- 发布在独立发布分支或标签上完成；`main` 为稳定主干，`dev`（若存在）为开发线。
- 历史标签不可移动或删除。

## 6. 发布步骤

1. 更新 `VERSION`、`CHANGELOG.md`、`MANIFEST.json`。
2. 运行 `python3 validation/validate.py`，必须全部通过。
3. 提交并创建带注释标签 `git tag -a vX.Y.Z -m "..."`。
4. 更新平台适配的 `platform.yaml`（`core_version_tested`）。
5. 通知各平台按 `update-guide.md` 同步（若需重新初始化需显式标注）。
