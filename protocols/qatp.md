# QiYun Agent Task Protocol（QATP）完整协议

> 文档编号：PRT-001 | 版本：1.0.0 | 层级：CORE | 协议版本：1.0.0

## 1. 目的与适用范围

QATP 是 QiYun AI Software Company 唯一的任务派发与跟踪协议。所有跨角色工作必须使用 QATP 任务单；没有任务单的工作不得执行（GR-02、GR-03、GR-10）。本协议适用于所有平台（WorkBuddy / Trae Code / Qoder）和所有项目。

## 2. 任务单格式

- 序列化：JSON（机器校验用，Schema 见 `schemas/task.schema.json`）或等价 YAML 映射（模板见 `templates/task.yaml`）。
- 编码：UTF-8；时间：ISO 8601（带时区）。
- 任务单的 `history`、`approvals`、`evidence` 为可选扩展字段，记录持久化过程。

## 3. 必填字段（17 项）

| 字段 | 类型 | 说明 | 约束 |
| --- | --- | --- | --- |
| `protocol_version` | string | QATP 协议版本 | 固定 `"1.0.0"` |
| `task_id` | string | 任务唯一标识 | 正则 `^[A-Z][A-Z0-9_-]*$`，全项目唯一 |
| `project_id` | string | 项目标识 | 非空 |
| `title` | string | 任务标题 | 非空、简洁 |
| `objective` | string | 任务目标（要解决什么） | 非空、可检验 |
| `owner` | string | 唯一最终负责人（角色/Agent ID） | 单个值，存在于角色目录或注册表 |
| `assigned_agents` | array<string> | 执行 Agent 列表 | 至少 1 项，引用有效 ID |
| `dependencies` | array<string> | 前置任务 `task_id` | 可为空数组；不得引用自身 |
| `allowed_scope` | array<string> | 允许读写的范围（路径/资源/环境） | 至少 1 项 |
| `forbidden_scope` | array<string> | 禁止触碰的范围 | 至少 1 项（可为显式禁止清单） |
| `risk_level` | enum | 风险等级 | `LOW` / `MEDIUM` / `HIGH` / `CRITICAL` |
| `acceptance_criteria` | array<object> | 验收标准 | 至少 1 条，每条可验证 |
| `deliverables` | array<string> | 交付物清单 | 至少 1 项 |
| `approval_required` | enum | 需要的审批级别 | `NONE` / `CTO` / `CEO` |
| `status` | enum | 任务状态 | 见第 4 节 14 个状态 |
| `created_at` | date-time | 创建时间 | ISO 8601 |
| `updated_at` | date-time | 最后更新时间 | ISO 8601，>= created_at |

`acceptance_criteria` 每项结构：

```json
{ "id": "AC-1", "description": "验收标准描述", "verification": "如何验证（命令/方法/证据）" }
```

## 4. 任务状态（14 个）

`BACKLOG`、`ANALYSIS`、`PLANNING`、`APPROVAL_REQUIRED`、`READY`、`IN_PROGRESS`、`REVIEW`、`TESTING`、`ACCEPTANCE`、`DONE`、`BLOCKED`、`FAILED`、`REWORK`、`CANCELLED`。

机器可读定义（进入条件、退出条件、责任人、合法迁移）见 `protocols/task-state-machine.yaml`，与本节及 `schemas/task.schema.json` 必须保持一致。

### 4.1 状态定义

| 状态 | 进入条件 | 退出条件 | 责任人 |
| --- | --- | --- | --- |
| `BACKLOG` | 任务被登记到待办池，尚未开始分析 | CTO 决定进入分析 → `ANALYSIS`；或直接取消 → `CANCELLED` | CTO |
| `ANALYSIS` | 已开始需求/范围/约束分析 | 需求、范围、验收标准草案完成 → `PLANNING`；阻塞 → `BLOCKED` | PMO（协同 Product） |
| `PLANNING` | 分析完成，开始任务拆分与风险评估 | 17 个必填字段齐全、风险评估完成、可执行条件明确 → `APPROVAL_REQUIRED`（需审批）或 `READY`（无需审批） | PMO / Chief Architect / 部门负责人 |
| `APPROVAL_REQUIRED` | 需要 L2/L3 审批且尚未获得批准 | 获得对应审批（`APPROVED` / `APPROVED_WITH_CONDITIONS`）→ `READY`；被拒绝 → `BLOCKED` | CTO |
| `READY` | 任务单完整、依赖已 `DONE`、审批（如需）已完成、Agent 已分配 | owner 开始执行 → `IN_PROGRESS`；阻塞 → `BLOCKED` | CTO |
| `IN_PROGRESS` | 执行开始，文件写入边界已声明、唯一 owner 已确认 | 交付物完成、自测证据齐备并提交测试 → `TESTING`；失败 → `FAILED`；阻塞 → `BLOCKED` | 任务 owner（执行 Agent） |
| `TESTING` | 开发交付完成、具备可测试构建（G3 集成测试） | 测试报告完整（命令/环境/退出码/结果）、无 P0/P1 未关闭 → `REVIEW`；不通过 → `REWORK` | QA Lead / QA Director |
| `REVIEW` | 测试通过，进入 G4 独立审查（代码/安全/架构） | 审查通过 → `ACCEPTANCE`；需修改 → `REWORK`；阻断缺陷 → `FAILED` | 独立审查 Agent / QA Director / Security Officer |
| `ACCEPTANCE` | 审查通过、交付清单与证据齐备（G5） | 验收结论 `PASS` 或 `CONDITIONAL PASS` 且审批齐备 → `DONE`；不通过 → `REWORK` | QA Director（CTO 复核） |
| `DONE` | 验收通过、交付物归档、证据齐备、审批齐全 | 终态；关闭并归档记录 | CTO |
| `BLOCKED` | 存在阻塞：依赖未满足、审批未获、环境不可用、超时（2 次无进展）、外部依赖 | 阻塞原因解除并记录 → 返回阻塞前的合法状态 | CTO |
| `FAILED` | 执行失败或验收失败且无法直接继续 | CTO 决定返工 → `REWORK`；或取消 → `CANCELLED` | CTO |
| `REWORK` | 审查/测试/验收不通过，已列出未满足的验收项 | 返工完成并重新提交 → `IN_PROGRESS`（继续开发）或 `TESTING`（仅补测试证据） | CTO / 部门负责人 |
| `CANCELLED` | 决定取消（CEO 指令、范围取消、不可行、超时放弃） | 终态；记录取消原因 | CTO |

### 4.2 状态迁移规则

1. 只允许 `task-state-machine.yaml` 中声明的迁移；跳态视为违规。
2. 每次迁移必须更新 `updated_at`，并在 `history` 追加一条记录（`at`、`from`、`to`、`by`、`reason`、`evidence_refs`）。
3. `DONE` 与 `CANCELLED` 为终态，不可再迁移。
4. `BLOCKED` 解除后必须回到进入阻塞前的状态（记录在 `history`）。
5. 阶段与状态对应：G0 对应 `ANALYSIS`/`PLANNING`；G1 对应 `PLANNING`/`READY`；G2 对应 `IN_PROGRESS`；G3 对应 `TESTING`；G4 对应 `REVIEW`；G5 对应 `ACCEPTANCE`。

## 5. 可选扩展字段

| 字段 | 说明 |
| --- | --- |
| `priority` | `P0`-`P3` 或 `high`/`medium`/`low` |
| `parent_task_id` | 父任务 |
| `permission_level` | `L1` / `L2` / `L3`（由 `risk_level` 推导，显式记录） |
| `write_owners` | 文件/目录 → 唯一写入 Agent ID 的映射 |
| `approvals` | 审批记录数组（见 `schemas/approval.schema.json`） |
| `evidence` | 证据引用数组（命令、退出码、产物路径） |
| `history` | 状态迁移历史 |
| `tags` | 标签 |
| `environment` | 目标环境标识（dev/staging/prod） |
| `platform` | 创建平台（workbuddy/trae/qoder） |
| `notes` | 备注/风险登记 |

## 6. 审批与风险映射

| `risk_level` | 默认 `permission_level` | `approval_required` |
| --- | --- | --- |
| `LOW` | L1 | `NONE` |
| `MEDIUM` | L2 | `CTO` |
| `HIGH` | L2（涉生产/付费/破坏/外部 → L3） | `CTO`（涉 L3 → `CEO`） |
| `CRITICAL` | L3 | `CEO` |

## 7. 角色引用规则

- `owner` 与 `assigned_agents` 的值必须存在于 `agents/registry.yaml` 的 `agent_id`，或 `organization/roles.yaml` 中的 `role_id`（含管理角色与部门负责人）。
- `owner` 必须是 `assigned_agents` 之一，或为负责验收的管理角色（在任务单中显式说明）。

## 8. 持久化要求

任务单及状态历史必须持久化到项目记录位置（见平台适配规范 `platforms/<platform>/project-rules.md` 的本地规则与 `init-guide.md`）。任务关闭后不可删除记录。

## 9. 示例

合法示例见 `examples/example-task.json`；空白模板见 `templates/task.yaml`。
