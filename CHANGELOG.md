# Changelog

本文件记录 QiYun-AISC-Standard 的所有版本变更。格式遵循 `governance/change-control.md` 与 `standards/versioning-standard.md`：每条记录包含变更版本、变更时间、变更原因、变更文件、兼容性影响、是否需要平台重新初始化。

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
