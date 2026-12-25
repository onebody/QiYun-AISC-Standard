# Examples 示例目录

> 文档编号：DOC-009 | 版本：1.1.0 | 层级：CORE

## 1. 文件说明

| 文件 | 用途 | 校验方式 |
| --- | --- | --- |
| `example-task.json` | QATP 任务单合法样例 | `schemas/task.schema.json` |
| `example-approval.json` | 审批记录合法样例 | `schemas/approval.schema.json` |
| `example-test-report.json` | 测试报告（JSON）合法样例 | `schemas/test-report.schema.json` |
| `example-handoff.json` | 结构化 Handoff（Agent 间交接）合法样例 | `schemas/handoff.schema.json` |
| `example-agent.yaml` | 新增专业角色定义样例（proposed 状态，未登记） | `schemas/agent.schema.json` |
| `example-platform-init-record.yaml` | 平台初始化/版本锁定记录样例 | 仅 YAML 解析与字段核对 |
| `trae-usage-case.md` | Trae Code 端到端使用案例（初始化 + QATP 任务 G0-G5 交付 + 操作员验收） | 文档核对（案例内命令由操作员执行） |

## 2. 说明

- 示例文件中的 URL、Commit、ID、时间均为示例值，不代表任何真实环境或真实初始化。
- `example-agent.yaml` 的 `prompt_ref` 指向示例路径，仅用于演示扩展流程；实际新增角色必须同步新增提示词、登记注册表并通过校验。
- `example-handoff.json` 对应 `protocols/handoff-protocol.md` 第 7 节的结构化 JSON Handoff；字段缺一不可。
- `trae-usage-case.md` 按 `platforms/trae/capabilities.md` 的降级方案设计，平台能力未验证项须如实标 `TO_VERIFY` / `NOT_RUN`，不得虚构平台功能。
- 修改示例后必须运行 `python3 validation/validate.py` 确认通过。
