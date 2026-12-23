# 审批规范

> 文档编号：GOV-004 | 版本：1.0.0 | 层级：CORE

## 1. 原则

1. **显式批准**：审批只能是显式的 `APPROVED` / `REJECTED` / `APPROVED_WITH_CONDITIONS`，沉默、超时、默认通过均不视为批准。
2. **先批后做**：需要审批的操作必须获得批准记录后才可执行；不得先执行再补审批（紧急止损回滚除外，需 24 小时内补录）。
3. **留痕**：每次审批生成一条审批记录（模板见 `templates/approval-request.yaml`，Schema 见 `schemas/approval.schema.json`）。
4. **分级**：按 `authority-matrix.md` 的 L1/L2/L3 分级完成审批链。

## 2. 审批等级

| 等级 | 触发条件 | 审批人 | 必要性 |
| --- | --- | --- | --- |
| L1 | 普通研发操作，风险等级 LOW | 任务 owner 所属负责人（CTO 委派时任务单即为授权） | 记录在任务单 |
| L2 | 重要技术变更，风险等级 MEDIUM/HIGH；或涉及架构、依赖、数据模型 | CTO | 必须记录审批链 |
| L3 | 生产、付费、破坏性、外部影响操作；或风险等级 CRITICAL | CEO | 必须 CEO 显式批准 |

## 3. 审批流程

```
申请人撰写 approval-request（含风险、范围、回滚方案）
   ↓
CTO 初审（核对等级、范围、回滚方案、证据要求）
   ↓ L1: 归档为任务单授权记录
   ↓ L2: CTO 签署 -> 附条件则记录条件 -> 任务可执行
   ↓ L3: CTO 提交 CEO -> CEO 显式批准/拒绝/附条件批准
   ↓
记录到项目持久化的 approvals 列表（任务单 approvals 字段或审批台账）
   ↓
执行；执行结果与回滚验证写入交付物
```

## 4. 审批请求必备内容

- `approval_id`、`task_id`、`requested_by`、`requested_at`
- `permission_level`（L1/L2/L3）与 `risk_level`
- `action`：拟执行的操作、涉及对象（仓库/分支/环境/服务/文件）
- `scope`：影响范围与影响面
- `rollback_plan`：回滚步骤、回滚验证方式
- `evidence_refs`：支撑材料（方案、测试报告、变更差异）
- `conditions`：审批人附加条件（如有）

## 5. 审批结果处理

| 结果 | 处理 |
| --- | --- |
| `APPROVED` | 记录后按范围执行；超出范围需重新申请 |
| `APPROVED_WITH_CONDITIONS` | 逐条落实条件并在交付物中引用条件编号；条件未满足不得执行 |
| `REJECTED` | 任务置为 `BLOCKED` 或退回 `REWORK`，记录理由，禁止执行该操作 |
| 待定/未响应 | 保持 `APPROVAL_REQUIRED`，不得推进 |

## 6. 高风险（L3）审批专项

L3 审批必须同时满足以下条件，缺一不可：

1. 有明确的回滚方案与已验证的回滚路径（或明确不可回滚并获 CEO 书面接受）。
2. 有充分测试证据（集成测试、或等效验证），证据中不得包含 `NOT_RUN` 冒充通过。
3. 影响范围已列表，且已通知相关方（PMO 记录）。
4. 已有独立的审查意见（QA Director 或 Security Officer 至少其一）。
5. 审批记录中记录 CEO 的明确决定与时间。

禁止以"提示词中已说明"替代真实权限控制。平台的工具权限、操作系统权限、Git 保护与隔离必须作为实际执行边界（见 `security-and-permissions.md` 第 2 节）。

## 7. 审批台账

项目必须维护审批台账（持久化位置见平台适配规范），字段至少包含：

`approval_id, task_id, permission_level, risk_level, requested_by, requested_at, reviewed_by, decision, decided_at, conditions, rollback_plan, evidence_refs`

## 8. 撤销与失效

- 审批仅对申请中描述的范围与对象有效；对象变更、范围扩大、超过有效期（默认 7 天或按项目规定）即失效，需重新申请。
- 发现执行偏离批准范围时，立即停止、回滚，并按升级协议上报。
