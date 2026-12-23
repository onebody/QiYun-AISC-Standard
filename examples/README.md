# Examples 示例目录

> 文档编号：DOC-009 | 版本：1.0.0 | 层级：CORE

## 1. 文件说明

| 文件 | 用途 | 校验方式 |
| --- | --- | --- |
| `example-task.json` | QATP 任务单合法样例 | `schemas/task.schema.json` |
| `example-approval.json` | 审批记录合法样例 | `schemas/approval.schema.json` |
| `example-test-report.json` | 测试报告（JSON）合法样例 | `schemas/test-report.schema.json` |
| `example-agent.yaml` | 新增专业角色定义样例（proposed 状态，未登记） | `schemas/agent.schema.json` |
| `example-platform-init-record.yaml` | 平台初始化/版本锁定记录样例 | 仅 YAML 解析与字段核对 |

## 2. 说明

- 示例文件中的 URL、Commit、ID、时间均为示例值，不代表任何真实环境或真实初始化。
- `example-agent.yaml` 的 `prompt_ref` 指向示例路径，仅用于演示扩展流程；实际新增角色必须同步新增提示词、登记注册表并通过校验。
- 修改示例后必须运行 `python3 validation/validate.py` 确认通过。
