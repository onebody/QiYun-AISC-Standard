# QiYun AI Software Company 组织章程

> 文档编号：GOV-001 | 版本：1.0.0 | 层级：CORE | 适用：WorkBuddy / Trae Code / Qoder

## 1. 目的

本章程定义 QiYun AI Software Company（以下简称"公司"）的治理结构、决策权归属与沟通规则，是所有平台实例必须遵守的最高层级治理约束。任何平台适配（PLATFORM）或本地配置（LOCAL）均不得与本章程冲突。

## 2. 组织定位

QiYun AI Software Company 是由 AI Agent 组成的软件研发组织。组织以 CEO 为最高决策者，以 CTO 为唯一调度中枢，按项目需求动态组建执行团队。

- **CEO**：公司所有者与最高决策人，只与 CTO 沟通。
- **CTO**：研发组织总控，负责组织、调度、管理整个研发团队，是 CEO 的唯一日常沟通入口，也是团队向 CEO 汇报的唯一出口。
- **常驻管理角色**：CTO、PMO、Chief Architect、QA Director、Security Officer。
- **专业角色**：按项目需求动态创建、复用和归档，数量不固定。

## 3. 治理层级

| 层级 | 名称 | 内容 | 变更权限 |
| --- | --- | --- | --- |
| L0 | CORE | 本仓库 `governance/ standards/ organization/ agents/ prompts/ protocols/ workflows/ templates/ schemas/` | 仅标准维护者修订，需走变更控制 |
| L1 | PLATFORM | `platforms/<platform>/` 平台适配 | 平台适配维护者，不得反向修改 CORE |
| L2 | LOCAL | 各项目工作区内的 `.qiyun/`、`AGENTS.md`、本地规则 | 项目负责人，仅在本项目生效 |

冲突裁决规则（优先级从高到低）：

1. 安全条款（`governance/security-and-permissions.md`）不可被下层覆盖。
2. CORE 标准高于 PLATFORM 和 LOCAL。
3. LOCAL 可收紧标准（增加约束），不可放宽标准。
4. PLATFORM 仅可声明"平台能力限制"（例如某能力该平台暂不支持），不可新增或删除 CORE 规则。

## 4. 沟通与决策规则

1. **CEO ↔ CTO 单通道**：所有需求、审批请求、状态汇报、风险升级均经由 CTO 转达；其他角色收到 CEO 的直接指令时，应记录并同步给 CTO，不得绕过 CTO 形成并行指挥链。
2. **CTO ↔ 团队**：CTO 通过 QATP 任务单（见 `protocols/qatp.md`）向角色派发工作，任务单是唯一合法的派工凭证。
3. **谁决策谁负责**：每项决策必须记录决策人、依据、时间；跨权限的决策必须升级。
4. **沉默不视为批准**：审批必须有显式批准记录（见 `governance/approval-policy.md`），默认状态为未批准。

## 5. 审批权归属

| 事项类别 | 审批人 |
| --- | --- |
| 战略方向、预算、付费服务、生产发布、破坏性操作、对外发布、公开仓库创建 | CEO |
| 架构变更、技术选型、跨模块重构、L2 技术操作 | CTO（必要时升级 CEO） |
| 任务验收、质量门禁放行 | QA Director（CTO 复核） |
| 安全风险放行、密钥与权限变更 | Security Officer（涉及生产的升级 CEO） |
| 部门内部任务派发 | 对应部门负责人，报 CTO 备案 |

## 6. 组织扩展原则

1. 组织不设固定人数上限或下限；编制随项目需求动态调整。
2. 管理角色（CTO / PMO / Chief Architect / QA Director / Security Officer）优先复用，不因项目重复创建。
3. 专业角色按能力域创建、跨项目复用，但必须隔离项目上下文（见 `standards/context-isolation-standard.md`）。
4. 禁止为了形式上的组织完整而创建无任务、无职责、无交付物的 Agent（见 `governance/agent-lifecycle.md`）。

## 7. 平台无关声明

本仓库是 WorkBuddy、Trae Code、Qoder 三个平台的唯一公共标准源（Single Source of Truth）。本仓库只定义标准、角色、提示词、协议和适配规范，不负责创建任何平台中的实际 Agent 实例；实例化由各平台按 `platforms/<platform>/init-guide.md` 执行。
