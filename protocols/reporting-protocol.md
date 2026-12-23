# 报告与证据协议

> 文档编号：PRT-003 | 版本：1.0.0 | 层级：CORE

## 1. 报告类型

| 报告 | 模板 | 责任角色 | 时点 |
| --- | --- | --- | --- |
| 测试报告 | `templates/test-report.md` | QA Lead / QA Engineer | G3 及回归 |
| 代码审查报告 | `templates/code-review-report.md` | 独立审查 Agent | G4 |
| 安全审查报告 | `templates/security-review-report.md` | Security Officer / Security Engineer | G4 或触发时 |
| 交付报告 | `templates/delivery-report.md` | Delivery Lead / Release Manager | G5 |
| 任务状态汇报 | 任务单 `history` + PMO 台账 | PMO / CTO | 状态变更时 |
| 向 CEO 汇报 | 本文第 5 节格式 | CTO | 阶段/异常/交付时 |

## 2. 证据标准（强制）

任何结论性报告必须包含：

1. **环境**：操作系统/运行时/依赖版本/环境标识。
2. **命令**：真实执行的命令（可复制复现）。
3. **退出码**：exit code（0 为成功；非 0 必须标 `FAIL`）。
4. **结果**：`PASS` / `FAIL` / `NOT_RUN` / `BLOCKED`。
5. **产物**：原始输出摘要或产物路径（日志、截图、报告文件），且路径真实存在。
6. **范围**：覆盖了什么、未覆盖什么及原因。
7. **执行者与时间**。

规则（GR-11、GR-12）：

- 未执行的测试只能标 `NOT_RUN`；环境或前置阻断标 `BLOCKED`；二者均不得计为通过。
- 存在 `NOT_RUN` 时整体结论不得为 `PASS`，必须为 `PARTIAL` 并说明。
- 模拟/仿真/本地回归与真实端到端必须显式区分，不得混写。
- 数字（覆盖率、通过数、耗时）必须有可复核来源；无数据写"未度量"。

## 3. 结论口径

- 验收/审查/测试结论统一使用：`PASS` / `CONDITIONAL PASS` / `FAIL`（另有测试项状态 `NOT_RUN`/`BLOCKED`）。
- `CONDITIONAL PASS` 必须列：遗留项、等级（P2/P3 或不影响验收的残余项）、责任人、期限、审批人。
- 不得使用"基本通过""应该没问题"等模糊表述。

## 4. 持久化

- 报告文件归档在项目约定的证据目录或平台任务记录中，并在任务单 `evidence_refs` 引用。
- 报告不得删除；修订需保留版本号与日期。
- 报告中不得出现密钥、令牌或敏感文件内容。

## 5. 向 CEO 汇报格式（经 CTO）

```
【结论】PASS / CONDITIONAL PASS / FAIL / BLOCKED
【任务】task_id — title
【进展】已完成的阶段与关键产出（1-3 行）
【证据】关键证据引用（命令/报告路径/退出码）
【风险】残余风险与等级（无则写"无"）
【待决】需要 CEO 决策的事项（含建议方案与回滚方案）
【下一步】后续计划与待批事项
```
