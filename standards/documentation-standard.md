# 文档标准

> 文档编号：STD-007 | 版本：1.0.0 | 层级：CORE

## 1. 文档类型

| 类型 | 位置 | 说明 |
| --- | --- | --- |
| 治理规范 | `governance/` | 组织章程、规则、权限、审批、安全、生命周期 |
| 工程标准 | `standards/` | 开发、质量、提示词、版本、同步、隔离、文档 |
| 组织定义 | `organization/` | 架构图、角色目录（YAML） |
| 角色与提示词 | `agents/`、`prompts/` | Agent 定义与提示词 |
| 协议 | `protocols/` | QATP、交接、报告、升级 |
| 工作流 | `workflows/` | 生命周期与各研发工作流 |
| 模板 | `templates/` | 任务、报告、ADR、交接记录等模板 |
| 数据 Schema | `schemas/` | JSON Schema |
| 平台适配 | `platforms/<platform>/` | 平台专属适配与初始化说明 |
| 校验与验收 | `validation/` | 校验脚本与验收测试计划 |
| 说明文档 | `docs/` | 仓库指引、初始化指南、Git 说明、术语表 |
| 示例 | `examples/` | 合法样例文件 |

## 2. 文档头部规范

每份文档（Markdown）顶部必须有一个一级标题和frontmatter式说明行（可用引用块）：

```
# 标题
> 文档编号：GOV-001 | 版本：1.0.0 | 层级：CORE
```

- 编号规则：GOV（治理）、STD（标准）、ORG（组织）、PRT（协议）、WFL（工作流）、TPL（模板）、SCH（Schema）、PLT（平台）、VAL（校验）、DOC（说明）。
- 层级只能是 `CORE` 或 `PLATFORM` 或 `LOCAL`。
- 文档版本与 `VERSION` 保持一致（PATCH 级文字修订需同步）。

## 3. 内容要求

1. 结论先行，规则可执行、可验证，避免模糊词。
2. 关键规则使用 MUST / MUST NOT 或"必须/禁止"表述。
3. 引用其他文档使用相对路径（如 `../governance/approval-policy.md`）。
4. 不使用 TODO/TBD 作为核心内容占位；未完成事项必须显式标注"待验证（TO_VERIFY）"并附验证方式。
5. 不确定的平台能力标注 `TO_VERIFY`，注明验证方法，不虚构。
6. 数据、数字、命令必须真实可核对；示例文件必须通过校验。

## 4. 双语文档（可选）

标识符与字段用英文；正文用中文；若需要英文版，放在同目录 `<name>.en.md`，并标注与中文版同步的版本。

## 5. 校验

`validation/validate.py` 对文档执行：编号与版本头存在、无 TODO 占位、无禁用词、内部链接引用的文件存在（对 Markdown 中形如 `` `path/to/file.md` `` 的路径做存在性提示检查）。
