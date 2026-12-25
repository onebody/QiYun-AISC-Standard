# 任务交接记录模板

> 模板编号：TPL-009 | 版本：1.1.0 | 层级：CORE

## 1. 基本信息

| 字段 | 内容 |
| --- | --- |
| `handoff_id` | HO-<task_id>-<seq> |
| `task_id` | 关联任务 |
| `from_agent` | 移交方 |
| `to_agent` | 接手方 |
| `at` | ISO 8601 |
| `state` | 任务当前状态 |

## 2. 已完成

| 项目 | 产物/路径 | 证据 |
| --- | --- | --- |
| ... | ... | ... |

## 3. 未完成

| 项目 | 原因 | 建议 |
| --- | --- | --- |
| ... | ... | ... |

## 4. 关键决策与依据

- 决策 1：...（ADR/参考）
- 决策 2：...

## 5. 未解决问题与风险

| 编号 | 描述 | 影响 | 建议处理 |
| --- | --- | --- | --- |
| ... | ... | ... | ... |

## 6. 证据引用

- 命令/退出码：...
- 报告路径：...
- 产物路径：...

## 7. 下一步与边界

- 下一步建议：...
- `allowed_scope` / `forbidden_scope` 说明：...
- 权限与设备说明：...

## 8. 接手确认

- 接手方核对完成：是 / 否
- `acknowledged`: true / false
- 接手方备注：...

## 9. 结构化 JSON Handoff（Agent 间交接必填）

按 `protocols/handoff-protocol.md` 第 7 节，Agent 之间任务转交、子任务回传、阶段移交或暂停移交给人时，必须输出以下 JSON 结构（可用代码块包裹，前面只允许少量自然语言说明）。Schema 见 `schemas/handoff.schema.json`，合法示例见 `examples/example-handoff.json`。

```json
{
  "task_id": "T-EXAMPLE-001",
  "phase": "G2→G3",
  "status": "completed",
  "goal": "原始目标（不得丢失）",
  "facts": ["已确认、不可推翻的事实"],
  "pending_todos": ["待执行任务"],
  "artifacts": ["产物路径/日志/报告引用"],
  "risk_and_block": ["风险、卡点、需确认项"],
  "handoff_to": "qa-engineer",
  "handoff_from": "backend-engineer",
  "instruction_for_receiver": "给接收方的明确指引"
}
```

字段与第 1-8 节 Markdown 模板的对应关系：`handoff_from`/`handoff_to` 对应 `from_agent`/`to_agent`；`facts`/`pending_todos` 对应已完成与未完成项；`artifacts` 对应产物与证据引用；`risk_and_block` 对应未解决问题与风险；`instruction_for_receiver` 对应下一步与边界。结构化 JSON 为必填，Markdown 内容用于人读归档。
