# WorkBuddy 平台能力说明

> 文档编号：PLT-WB-001 | 版本：1.0.0 | 层级：PLATFORM | 适配版本：1.0.0 | CORE：1.0.0

## 1. 平台定位（适配层视角）

WorkBuddy 作为三平台之一，承载 QiYun AI Software Company 的 AI 研发团队实例化、日常运行与任务记录。本目录只提供"如何把 CORE 标准落到 WorkBuddy"的适配规范，不定义 WorkBuddy 的私有能力。

## 2. 状态说明

本适配层编写时**未在 WorkBuddy 内实测平台能力**，因此所有平台特异性能力默认标记 `TO_VERIFY`（待验证）。标记含义：

- `VERIFIED`：已在平台内验证并记录证据（当前无）。
- `ASSUMED`：合理假设，需验证（当前无）。
- `TO_VERIFY`：尚未验证，不得作为已确认能力使用；使用前必须按验证方法确认并在 `platform.yaml` 更新状态。

**不得虚构 WorkBuddy 的 API、文件格式、配置路径或内置能力。**

## 3. 能力清单（与 `platform.yaml` 的 `capabilities` 对应）

| 能力 ID | 能力 | 状态 | 影响 | 未验证/不可用时的降级方案 |
| --- | --- | --- | --- | --- |
| `agent-instances` | Agent 实例/角色创建 | TO_VERIFY | 团队能否在平台内例化 | 由操作员在 WorkBuddy 内手工配置角色；不得在未确认前假定存在自动创建能力 |
| `rules-files` | 项目规则文件机制 | TO_VERIFY | 规则如何加载生效 | 将规则内容直接放入各角色提示词前部（标明 CORE 来源） |
| `tool-permissions` | 工具权限粒度控制 | TO_VERIFY | L1/L2/L3 能否技术落地 | 通过操作员人工确认、独立账号/目录权限收紧（见 `tool-permissions.md`） |
| `skills-experts` | Skills / 专家模式 | TO_VERIFY | 角色能否模块化复用 | 以提示词文件 + 角色配置替代，按需粘贴/引用 |
| `workspace-isolation` | 工作区与分支隔离 | TO_VERIFY | 并行任务隔离 | 并行写任务强制串行；或由操作员手工建目录副本/分支 |
| `task-persistence` | 任务记录持久化 | TO_VERIFY | 台账与审计 | 落盘为项目内文件（`tasks/<task_id>.json`），由 PMO 维护 |
| `subagent-delegation` | 子 Agent 委派 | TO_VERIFY | CTO 调度能力 | 由操作员按任务单切换执行角色，CTO 记录派工 |
| `model-parameters` | 模型与上下文配置 | TO_VERIFY | 上下文容量与并行度 | 任务拆分更细，减少单任务上下文 |

## 4. 降级总原则

1. 平台不支持的隔离/权限能力，一律降级为**更严格**（串行、人工审批）并在任务单 `notes` 记录"降级"。
2. 降级不得削弱安全条款、证据要求与审批链。
3. 任何降级都不得假装平台已提供该能力。

## 5. 验证与更新

完成任一 `TO_VERIFY` 项验证后，必须更新 `platforms/workbuddy/platform.yaml` 对应 `status` 为 `VERIFIED` 并在 `notes`/`verification_method` 记录证据（操作路径、截图说明、日期），随后提升 `adapter_version`（PATCH）并记入 `CHANGELOG.md`。
