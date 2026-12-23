# 动态 Agent 管理规范

> 文档编号：GOV-006 | 版本：1.0.0 | 层级：CORE

## 1. 生命周期总览

```
DISCOVER -> REUSE -> CREATE -> ASSIGN -> EXECUTE -> VERIFY -> ARCHIVE -> RELEASE
```

| 阶段 | 目标 | 负责人 | 产出 |
| --- | --- | --- | --- |
| DISCOVER | 识别任务所需能力域，查找现有角色能否覆盖 | CTO / PMO | 能力需求清单 |
| REUSE | 优先复用现有常驻角色或专业 Agent（跨项目复用需隔离上下文） | CTO | 复用决策记录 |
| CREATE | 确认无可用角色时创建新角色/新 Agent 定义 | CTO（管理角色需 CEO 知会） | 新 Agent 定义 + 注册表登记 |
| ASSIGN | 为任务分配 owner 与执行 Agent，写入 QATP 任务单 | CTO / 部门负责人 | 已派发任务单 |
| EXECUTE | 在授权范围内执行，持续更新任务状态与证据 | 部门负责人 / 专业 Agent | 交付物与状态历史 |
| VERIFY | 独立验证交付物与证据，验收或退回 | QA Director / 独立审查 Agent | 验收结论 |
| ARCHIVE | 归档项目专用 Agent，保留能力画像与历史表现 | PMO | 归档记录 |
| RELEASE | 释放调用实例、临时权限、工作区与上下文 | CTO / PMO | 释放记录 |

## 2. DISCOVER：能力需求识别

1. 由 CTO（或委托部门负责人）基于任务目标拆解能力域，如 `backend/java`、`embedded/esp-idf`、`qa/automation`、`security/network`、`infra/kubernetes`。
2. 能力域采用"类别/技术"命名，不限于既定清单；`agents/registry.yaml` 的 `capability_domains` 支持任意扩展。
3. 输出能力需求清单：任务、能力域、数量、是否并行、是否需隔离。

## 3. REUSE：复用决策（优先）

满足以下条件优先复用现有 Agent：

- 现有 Agent 的 `capability_domains` 覆盖所需能力域，且 `status` 为 `active`。
- 非同时占用冲突：同一 Agent 同一时刻不承接互相冲突的并行写任务。
- 跨项目复用时具备上下文隔离条件（隔离 PRINCIPLE 见 `standards/context-isolation-standard.md`）。

复用决策必须记录：复用的 `agent_id`、匹配的能力域、隔离方式、是否新建实例。

## 4. CREATE：创建新角色的判定与约束

仅在以下情况创建新角色/新 Agent：

1. 现有角色能力域无法覆盖，且无法通过组合现有角色完成。
2. 新能力将被多次使用（项目内复用 ≥ 2 次或明确跨项目需求）。
3. 需要独立审查者/独立验证者以满足角色分离（GR-09）。

禁止：

- 为了"组织看起来完整"而创建无任务、无交付物的 Agent。
- 重复创建已存在的常驻管理角色（GR-05）。
- 超出嵌套深度上限的无限递归创建（GR-04，上限 3 层）。

创建流程：按 `templates/agent-definition.yaml` 编写定义 -> 填入 9 个专业目录之一或新建类别目录 -> 登记 `agents/registry.yaml` -> 关联提示词 -> 校验通过后可用。

## 5. 数量控制

1. 常驻管理角色：CTO、PMO、Chief Architect、QA Director、Security Officer，全局各 1 名，随需例调用。
2. 专业角色：默认按"能力域 + 并行度需求"配置，不按"每任务 1 个"机械扩编。
3. 并发上限由 CTO 结合资源与评审成本动态决定，并记录在项目编制计划中。
4. 空闲超过项目约定周期（默认 14 天或项目结束）的项目专用 Agent 进入 ARCHIVE。

## 6. ASSIGN：任务分配

- 每个任务唯一 `owner`（最终负责人），`assigned_agents` 列表记录执行与协作者。
- 任务单必须包含 `allowed_scope` / `forbidden_scope` / `acceptance_criteria` / `risk_level` / `approval_required`。
- 分配时校验 Agent 能力匹配、状态可用、无冲突写入同一文件。

## 7. EXECUTE：执行与监控

- Agent 按任务单范围执行，关键节点更新状态（见 `protocols/qatp.md`）。
- 禁止越权读写；遇边界不清时停止并升级。
- 需记录证据：命令、环境、退出码、结果产物。

## 8. VERIFY：验证与失败处理

| 情形 | 处置 |
| --- | --- |
| 任务失败（`FAILED`） | 记录失败原因与证据；CTO 决定 `REWORK`（指派原或新 Agent）或取消 |
| 验收不通过 | 退回 `REWORK`，写清未满足的验收项 |
| 超时（超过任务单约定时限或 2 次无进展） | 判定超时：CTO 重新分配、拆分任务、或升级。超时任务状态置 `BLOCKED` 并记录原因 |
| 阻塞（`BLOCKED`） | 记录阻塞原因、依赖方、解除条件；由 CTO 跟踪解除 |
| 反复失败（同一任务 3 次 REWORK 仍不通过） | 升级 CTO 评估方案或角色是否不匹配；必要时更换 Agent |

## 9. 任务交接

交接必须产出交接记录（模板 `templates/handoff-note.md`，协议见 `protocols/handoff-protocol.md`），包含：

- 当前任务状态与已完成/未完成清单
- 关键决策与依据、未解决问题与风险
- 文件/产物位置、证据引用
- 下一步建议与权限/边界说明
- 交接双方与时间

交接后原 Agent 不再写入该任务文件，避免双写冲突（GR-08）。

## 10. ARCHIVE：归档

1. 项目结束或 Agent 闲置时，将项目专用 Agent 转入 `archived`，保留其定义、能力画像、历史任务表现摘要。
2. 更新 `agents/registry.yaml` 中的 `status`、`last_active_at`、`performance_summary`。
3. 归档不删除记录；重新启用时从 `archived` 转回 `active` 并检查定义版本。

## 11. RELEASE：释放

1. 回收临时权限、临时凭证、临时工作区、临时分支（如需保留分支则标记）。
2. 清理会话级上下文，避免跨项目信息泄露（GR-06）。
3. 记录释放时间与释放内容。

## 12. 能力与历史表现记录

每个 Agent 至少记录：

- `capability_domains`（能力域）
- `tech_stack_tags`（技术栈标签）
- `reuse_policy`（复用范围：global / project）
- `performance_summary`（任务数、一次通过率、返工原因摘要、平均耗时区间）
- `last_active_at`、`status`

表现数据来源于任务验收结果与测试报告，必须基于真实证据，不虚构。
