# 任务交接协议

> 文档编号：PRT-002 | 版本：1.1.0 | 层级：CORE

## 1. 适用场景

- 任务从一个角色转交给另一个角色（开发 → 测试，测试 → 审查，审查 → 验收）。
- Agent 复用/切换、超时重分配、返工重新指派。
- 任务暂停/阻塞前后的责任人变更。

## 2. 交接原则

1. **单一写入权**：交接后原责任方不再写入该任务文件（GR-08）。
2. **信息完整**：接手方不依赖口头补充即可继续工作。
3. **留痕**：交接记录写入持久化位置（任务 `history` 或交接记录文件）。
4. **边界清晰**：写明下一步的 `allowed_scope` 与 `forbidden_scope`。

## 3. 交接记录必填字段

Agent 之间发生任务转交、子任务回传、阶段移交或暂停移交给人时，必须同时输出第 7 节的结构化 JSON Handoff；本节 Markdown 字段用于人读记录与归档。

模板见 `templates/handoff-note.md`，包含：

| 字段 | 说明 |
| --- | --- |
| `handoff_id` | 唯一标识 |
| `task_id` | 所属任务 |
| `from_agent` / `to_agent` | 交接双方 Agent ID |
| `at` | ISO 8601 时间 |
| `state` | 任务当前状态 |
| `completed` | 已完成项清单 |
| `not_completed` | 未完成项与原因 |
| `decisions` | 关键决策与依据（含 ADR 引用） |
| `open_issues` | 未解决问题与风险 |
| `artifacts` | 文件/产物路径 |
| `evidence_refs` | 证据引用（命令/报告/日志路径） |
| `next_steps` | 下一步建议 |
| `scope_notes` | 权限与边界说明 |
| `acknowledged` | 接手方确认（bool） |

## 4. 交接流程

1. 移交方确认当前状态符合交接条件（阶段交付物齐备或已明确暂停）。
2. 移交方填写交接记录，列出证据路径。
3. 接手方核对：产物是否存在、证据是否可复核、边界是否清楚；有疑问退回补齐。
4. 接手方确认（`acknowledged: true`），写入任务 `history` 与 `assigned_agents` 变更（由 CTO 审批）。
5. 原移交方停止写入该任务文件。

## 5. 禁止事项

- 禁止不带证据的"口头交接"。
- 禁止在交接未确认时双方同时写入同一文件。
- 禁止在交接记录中写入密钥或敏感内容。
- 禁止将上一项目的私有上下文作为交接内容带入新项目（GR-06）。

## 6. 交接失败处理

接手方发现信息缺失或证据不可复核且移交方无法补齐时，上报 CTO；由 CTO 决定补充责任人或重新分配。超时仍无进展按 `governance/agent-lifecycle.md` 第 8 节处理。

## 7. 结构化 Handoff（Agent 间交接强制）

### 7.1 强制触发条件

只要发生以下任意场景，必须输出结构化 handoff，禁止自由文本直接交接：

1. 当前 Agent 无法独立完成，委派给另一个 Agent。
2. 子 Agent 完成任务，把结果交回给主调度。
3. 任务阶段性完成，移交下一角色继续处理。
4. 需要人工审批、确认、补充信息，把任务暂停移交给人。

### 7.2 必填字段（缺一不可）

| 字段 | 类型 | 说明 |
| --- | --- | --- |
| `task_id` | string | 全局唯一任务标识（符合 QATP `task_id` 规则） |
| `phase` | string | 当前阶段名称（如 `G2→G3`） |
| `status` | enum | `pending` / `running` / `completed` / `blocked` / `approved` / `rejected` |
| `goal` | string | 原始目标，不能丢失 |
| `facts` | array<string> | 已确认、不可推翻的事实清单（结论、已校验数据、约定） |
| `pending_todos` | array<string> | 接下来待执行任务列表 |
| `artifacts` | array<string> | 产物引用列表（文件、日志、输出、链接、版本） |
| `risk_and_block` | array<string> | 风险、卡点、需要确认项 |
| `handoff_to` | string | 接收方（Agent 名称 / `human`） |
| `handoff_from` | string | 发送方 |
| `instruction_for_receiver` | string | 给接收方的明确指引，不让接收方猜意图 |

机器可读 Schema：`schemas/handoff.schema.json`；合法示例：`examples/example-handoff.json`；人读模板：`templates/handoff-note.md` 第 9 节。

### 7.3 输出格式约束

1. 优先输出 JSON 结构包裹 handoff，前面可附少量自然语言说明。
2. 不允许把事实、待办、产物揉成一大段散文。
3. 接收方拿到后必须先解析这份 handoff，继承全部 `facts`，不得遗忘既有决策。
4. 格式不合法时，接收方应拒绝继续推进，要求重新输出合规 handoff。

### 7.4 禁止事项

- 禁止隐式交接、只丢结果不带上下文。
- 禁止覆盖、篡改已写入 `facts` 的确认结论。
- 禁止省略 `artifacts` 引用。
- 禁止在 handoff 中夹带无关闲聊。
