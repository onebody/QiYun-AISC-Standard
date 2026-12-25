# QiYun-AISC-Standard 仓库架构

> 文档编号：DOC-001 | 版本：1.1.0 | 层级：CORE

## 1. 定位

本仓库是 WorkBuddy、Trae Code、Qoder 三个平台共同使用的**唯一公共标准源（Single Source of Truth）**。它只定义标准、角色、提示词、协议与平台适配规范，**不创建任何平台中的实际 Agent 实例**。

## 2. 三层结构

```
┌──────────────────────────────────────────────────────────┐
│ CORE（公共标准仓库 = 本仓库）                            │
│ governance / standards / organization / agents /         │
│ prompts / protocols / workflows / templates / schemas    │
│ 优先级最高；安全条款不可被下层覆盖                        │
├──────────────────────────────────────────────────────────┤
│ PLATFORM（platforms/workbuddy | trae | qoder）           │
│ 平台适配：能力说明(含 TO_VERIFY)、角色配置、初始化提示词、│
│ 项目规则、工具权限、初始化/更新/验收测试                  │
│ 只能引用与追加，不得修改 CORE                             │
├──────────────────────────────────────────────────────────┤
│ LOCAL（各项目工作区本地配置）                            │
│ 只能收紧 CORE，不得放宽；冲突以 CORE 为准                 │
└──────────────────────────────────────────────────────────┘
```

## 3. 设计原则

1. **平台解耦**：CORE 不依赖任何平台 API、文件格式或路径；平台差异封装在 `platforms/<platform>/`。
2. **单一事实来源**：角色 ID、任务字段、状态集合、门禁、版本号各只有一处权威定义，其他文档引用它。
3. **机器可读**：角色（YAML）、状态机（YAML）、门禁（YAML）、任务/审批/报告/结构化 Handoff（JSON Schema）、仓库清单（MANIFEST.json）均可被脚本校验。
4. **可验证**：`validation/validate.py` 对目录、格式、引用、版本、一致性做自动化校验。
5. **安全内建**：权限分级（L1/L2/L3）、审批链、最小权限、隔离、证据要求写入标准；明确"提示词不能替代真实权限控制"。
6. **诚实标注**：未验证的平台能力标记 `TO_VERIFY`，不虚构；未执行的测试标 `NOT_RUN`。

## 4. 核心数据流

```
CEO 目标
  → CTO 创建 QATP 任务单（protocols/qatp.md / schemas/task.schema.json）
  → G0 需求（Product）→ G1 架构（Architecture）→ G2 开发（Engineering）
  → G3 测试（QA）→ G4 审查（QA Director / Security）→ G5 交付（Delivery）
  → 每阶段产出报告与证据（templates/、protocols/reporting-protocol.md）
  → 角色间交接必须输出结构化 Handoff（protocols/handoff-protocol.md 第 7 节）
  → 审批（governance/approval-policy.md）→ 任务 DONE → 归档（PMO）
```

## 5. 版本与同步

- 版本源：`VERSION`（SemVer）；变更记录：`CHANGELOG.md`；文件清单：`MANIFEST.json`。
- 平台初始化/更新只能使用发布标签，并记录：公共仓库地址、Release 版本、Git Commit、本地适配版本（`standards/versioning-standard.md`、`standards/sync-and-update-standard.md`）。

## 6. 扩展方式

- 新增专业角色：`agents/<category>/<id>.yaml` + `prompts/specialists/<id>.md` + `agents/registry.yaml` 登记（`agents/README.md`）。
- 新增平台：在 `platforms/` 下新建目录，按 12 文件模板提供适配，并更新 `organization`/`schemas` 中平台枚举（MAJOR/MINOR 变更）。
