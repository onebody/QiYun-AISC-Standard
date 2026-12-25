# Changelog

本文件记录 QiYun-AISC-Standard 的所有版本变更。格式遵循 `governance/change-control.md` 与 `standards/versioning-standard.md`：每条记录包含变更版本、变更时间、变更原因、变更文件、兼容性影响、是否需要平台重新初始化。

## [1.1.0] - 2026-12-26

- **变更版本**：1.1.0（MINOR，向后兼容新增；QATP 协议版本保持 1.0.0）
- **变更时间**：2026-12-26
- **变更原因**：新增 Agent 间结构化 Handoff 强制规范与 Trae Code 使用案例，补全交接协议、模板、Schema、示例与自动校验。
- **变更文件**：
  - 交接规范 `protocols/handoff-protocol.md`：新增第 7 节结构化 Handoff（强制触发条件、11 个必填字段、输出格式约束、禁止事项）
  - 模板 `templates/handoff-note.md`：新增第 9 节结构化 JSON Handoff 模板
  - Schema `schemas/handoff.schema.json`（新增）
  - 示例 `examples/example-handoff.json`（新增）、`examples/trae-usage-case.md`（新增 Trae Code 使用案例）、`examples/README.md`
  - 校验 `validation/validate.py`、`validation/checks.md`、`validation/acceptance-test-plan.md`
  - 版本与说明 `VERSION`、`CHANGELOG.md`、`MANIFEST.json`、`README.md`、`docs/directory-guide.md`、`docs/git-and-release.md`、`docs/getting-started.md`、`docs/glossary.md`
  - 版本引用 `organization/roles.yaml`、`agents/registry.yaml`、`protocols/task-state-machine.yaml`、`workflows/lifecycle-gates.yaml`、`platforms/*/platform.yaml`、`platforms/*/management-roles.yaml`、`platforms/*/specialist-roles.yaml`、`platforms/*/cto-init-prompt.md`、`platforms/*/capabilities.md`
- **兼容性影响**：non-breaking；新增结构化 Handoff 为 Agent 间交接强制格式，既有任务单结构、角色 ID、任务状态机与审批分级不变。
- **是否需要平台重新初始化**：no（平台适配版本保持 1.0.0，`core_version_tested` 更新为 1.1.0；平台按 `platforms/<platform>/update-guide.md` 同步即可）
- **校验**：`python3 validation/validate.py` 全量通过（13 组检查全部 PASS）。

## [1.0.0] - 2026-12-24

- **变更版本**：1.0.0（首个正式版本，CORE 1.0.0）
- **变更时间**：2026-12-24
- **变更原因**：建立 QiYun AI Software Company 公共标准仓库，作为 WorkBuddy、Trae Code、Qoder 三平台唯一公共标准源（Single Source of Truth）。
- **变更文件**：全部初始文件（详见 `MANIFEST.json`），涵盖：
  - 治理体系 `governance/`（组织章程、16 条治理规则、权限矩阵、审批规范、安全与权限、Agent 生命周期、风险、变更控制）
  - 工程标准 `standards/`（软件工程、质量门禁、提示词、版本、同步更新、上下文隔离、文档）
  - 组织架构 `organization/`（架构图、角色目录、部门定义、动态编制）
  - Agent 定义 `agents/`（5 个常驻管理角色 + 16 个专业角色 + 注册表 + 定义规范）
  - 提示词 `prompts/`（CTO 总控 1、常驻管理角色/部门负责人 12、专业角色 16）
  - 协议 `protocols/`（QATP 1.0.0、14 状态状态机、交接、报告与证据、升级）
  - 工作流 `workflows/`（G0-G5 生命周期、门禁 YAML、7 类工作流）
  - 模板 `templates/`（11 份）
  - JSON Schema `schemas/`（6 份）
  - 三平台适配 `platforms/`（workbuddy / trae / qoder 各 12 个文件）
  - 示例 `examples/`（6 个文件）
  - 校验 `validation/`（`validate.py`、`generate_manifest.py`、`checks.md`、`acceptance-test-plan.md`）
  - 说明 `docs/`（5 份）
- **兼容性影响**：首次发布，无历史版本需要兼容。
- **是否需要平台重新初始化**：no（首次初始化请按 `platforms/<platform>/init-guide.md` 执行）
- **平台适配说明**：三个平台的平台特异性能力均标记 `TO_VERIFY`，未在平台内实测，不虚构平台能力；初始化由操作员在平台内执行。
