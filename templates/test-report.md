# 测试报告模板

> 模板编号：TPL-002 | 版本：1.0.0 | 层级：CORE

## 1. 基本信息

| 字段 | 内容 |
| --- | --- |
| `report_id` | TR-<task_id>-<seq> |
| `task_id` | 对应 QATP 任务 |
| `project_id` | 项目标识 |
| `executed_by` | 执行 Agent ID |
| `reviewed_by` | QA Director / QA Lead |
| `executed_at` | ISO 8601 |
| `environment` | OS / 运行时版本 / 依赖版本 / 环境标识 |
| `commit` | 被测试代码的提交哈希（如适用） |

## 2. 测试范围

- 覆盖的验收标准：AC-1, AC-2, ...
- 未覆盖项及原因：...

## 3. 执行结果

| 用例 ID | 描述 | 关联验收标准 | 命令 | 退出码 | 结果 | 产物路径 |
| --- | --- | --- | --- | --- | --- | --- |
| TC-1 | ... | AC-1 | `npm test` | 0 | PASS | logs/unit.log |
| TC-2 | ... | AC-2 | `...` | 1 | FAIL | logs/err.log |
| TC-3 | ... | AC-3 | 未执行 | - | NOT_RUN | - |

结果枚举：`PASS` / `FAIL` / `NOT_RUN` / `BLOCKED`。

## 4. 缺陷清单

| 缺陷 ID | 等级 | 描述 | 复现步骤 | 状态 |
| --- | --- | --- | --- | --- |
| BUG-1 | P1 | ... | 1. ... 2. ... | open / fixed / closed |

## 5. 结论

- 整体结论：`PASS` / `PARTIAL` / `FAIL`（存在 NOT_RUN 时不得为 PASS）
- 缺陷统计：P0=0, P1=1, P2=0, P3=0
- 覆盖率：<有真实数据时填写，否则"未度量">

## 6. 规则提醒

1. 未执行的测试只能写 `NOT_RUN` 或 `BLOCKED`，不得写成 `PASS`。
2. 命令必须是真实可复现命令，退出码非 0 不得写 PASS。
3. 模拟/仿真/本地回归与真实端到端必须分开标注。
4. 不得留有占位符或待填项后即提交。
