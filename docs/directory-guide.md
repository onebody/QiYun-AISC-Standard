# 目录用途说明

> 文档编号：DOC-002 | 版本：1.1.0 | 层级：CORE

| 路径 | 层级 | 用途 | 主要内容 |
| --- | --- | --- | --- |
| `README.md` | CORE | 仓库总览、快速开始、验收状态入口 | 简介、结构、命令、版本 |
| `VERSION` | CORE | 唯一版本源（SemVer `MAJOR.MINOR.PATCH`） | 当前 `1.1.0` |
| `CHANGELOG.md` | CORE | 版本变更记录（版本/时间/原因/文件/兼容性/是否需平台重初始化） | 按版本倒序 |
| `MANIFEST.json` | CORE | 机器可读清单：版本、目录、平台、文件 sha256 | 由脚本生成并校验 |
| `governance/` | CORE | 治理体系：组织章程、16 条治理规则、权限矩阵、审批、安全、Agent 生命周期、风险、变更控制 | 8 份规范 |
| `standards/` | CORE | 工程标准：软件工程、质量门禁、提示词、版本、同步、上下文隔离、文档 | 7 份规范 |
| `organization/` | CORE | 组织架构：架构图、角色目录（YAML）、部门定义（YAML）、动态编制政策 | 4 个文件 |
| `agents/` | CORE | Agent 定义：常驻管理角色、8 类部门专业角色（YAML）、注册表/能力域目录、新增指南 | 21 个定义 + registry |
| `agents/<category>/` | CORE | 按部门分类的角色定义：`management` `product` `architecture` `design` `engineering` `qa` `security` `devops` `delivery` | 各 1-4 个定义 |
| `prompts/` | CORE | 提示词：`master/`（CTO 总控）、`departments/`（管理角色+部门负责人）、`specialists/`（专业角色）及装配说明 | 29 份提示词 |
| `protocols/` | CORE | 协议：QATP 完整协议、状态机（YAML）、交接（含结构化 Handoff）、报告与证据、升级 | 5 个文件 |
| `workflows/` | CORE | 生命周期与工作流：G0-G5 总览、门禁（YAML）、新项目/功能/Bug/重构/审计/测试/发布 | 9 个文件 |
| `templates/` | CORE | 可复制模板：任务、PRD、ADR、审批、交接（含 JSON Handoff）、测试/代码审查/安全审查/交付报告、Agent 定义、项目初始化 | 11 个文件 |
| `schemas/` | CORE | JSON Schema：任务、Agent、审批、测试报告、结构化 Handoff、平台适配清单、仓库清单 | 7 个 Schema |
| `platforms/` | PLATFORM | 三平台适配总览（`README.md`）与每个平台的 12 文件适配目录 | 37 个文件 |
| `platforms/workbuddy/` | PLATFORM | WorkBuddy 适配（能力、配置、初始化提示词、角色清单、规则、权限、Skills、初始化/更新/验收） | 12 个文件 |
| `platforms/trae/` | PLATFORM | Trae Code 适配（同上结构） | 12 个文件 |
| `platforms/qoder/` | PLATFORM | Qoder 适配（同上结构） | 12 个文件 |
| `examples/` | CORE | 合法示例文件（任务、审批、测试报告、结构化 Handoff、Agent、初始化记录）、说明与 Trae 使用案例 | 8 个文件 |
| `validation/` | CORE | 自动校验脚本、校验项说明、验收测试计划 | 3-4 个文件 |
| `docs/` | CORE | 仓库说明：架构、目录、快速开始（初始化指南）、Git/发布说明、术语表 | 5 个文件 |

## 使用建议

- **首次使用**：读 `README.md` → `docs/getting-started.md` → `docs/architecture.md`。
- **角色与提示词**：查 `agents/registry.yaml` → 对应 `agents/<category>/<id>.yaml` → `prompts/`。
- **平台落地**：查 `platforms/<platform>/init-guide.md` 与 `acceptance-test.md`。
- **端到端案例**：查 `examples/trae-usage-case.md`（Trae Code 初始化 + QATP 任务 G0-G5 交付 + 操作员验收）。
- **参与标准建设**：遵循 `governance/change-control.md` 与 `standards/versioning-standard.md`。
