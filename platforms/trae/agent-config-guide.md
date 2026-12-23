# Trae Code Agent 配置规范

> 文档编号：PLT-TRAE-002 | 版本：1.0.0 | 层级：PLATFORM

## 1. 目标

指导操作员将 CORE 中的角色定义与提示词装配为 Trae Code 内可运行的 Agent 实例。**不假设 Trae Code 的具体配置文件、目录或语法**；平台落位步骤均为 `TO_VERIFY`。

## 2. 配置原则

1. 只引用 CORE 原文，不复制改写；需要粘贴时采用"CORE 原文 + 平台适配补充"的拼装格式，并标注来源与版本。
2. 不得因平台限制删减：安全条款、禁止事项、升级条件、证据要求。
3. 每个实例绑定：`agent_id`、`prompt_ref`、`core_release`、`adapter_version`。
4. 实例命名：`trae-{{project_id}}-<agent_id>`（例如 `trae-PROJ001-cto`）。
5. 平台差异只写在 `PLATFORM` 说明段，不修改 CORE。

## 3. 角色装配步骤

| 步骤 | 操作 | 验证 | 状态 |
| --- | --- | --- | --- |
| 1 | 在 Trae Code 打开项目工作区（建议先确认 git 工作区干净或已备份） | 能看到项目文件与终端 | TO_VERIFY |
| 2 | 找到自定义 Agent / 模式 / 角色配置入口 | 可配置名称、提示词、工具/命令权限 | TO_VERIFY |
| 3 | 装配 CTO：`prompts/master/cto-master-prompt.md` + `platforms/trae/cto-init-prompt.md` | 10 个章节齐全 + 平台初始化指令 | TO_VERIFY |
| 4 | 实例名：`trae-{{project_id}}-cto` | 命名符合约定 | TO_VERIFY |
| 5 | 配置工具权限（见 `tool-permissions.md`）：先只读，再按任务放开白名单 | 默认只读；无生产凭证 | TO_VERIFY |
| 6 | 装配常驻管理角色（`management-roles.yaml`） | 4 个角色可调用 | TO_VERIFY |
| 7 | 按需装配专业角色（`specialist-roles.yaml`） | 仅创建有任务支撑的角色 | TO_VERIFY |
| 8 | 装配项目规则（`project-rules.md`） | 规则引用 CORE 版本 | TO_VERIFY |
| 9 | 执行 `acceptance-test.md` | 必测项全部 PASS | TO_VERIFY |

## 4. 提示词装配格式

```
[PLATFORM=trae][CORE={{core_version}}][PROJECT={{project_id}}]
<CORE 提示词原文>
---
<PLATFORM 说明：Trae Code 工具权限限制、终端命令规则、分支与工作区要求>
```

## 5. 编码类角色的额外要求

- 开发角色提示词必须保留：写入前检查 `git status`、不覆盖未提交修改、仅写 `allowed_scope`、自测证据要求。
- 终端命令执行前必须核对目标目录与设备；破坏性命令（删除、强推、重置）一律 L2/L3 审批。
- 依赖安装与共享配置修改属 L2。

## 6. 版本锁定

装配完成后按 `templates/project-init.md` 生成初始化记录并归档；记录中注明 `TO_VERIFY` 项与降级措施。
