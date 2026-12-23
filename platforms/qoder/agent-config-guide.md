# Qoder Agent 配置规范

> 文档编号：PLT-QODER-002 | 版本：1.0.0 | 层级：PLATFORM

## 1. 目标

指导操作员把 CORE 角色定义与提示词装配为 Qoder 中可运行的 Agent 实例。**不假设 Qoder 的具体配置文件、路径或语法**；平台落位步骤均为 `TO_VERIFY`。

## 2. 配置原则

1. 引用 CORE 原文，不复制改写；必要粘贴时采用"CORE 原文 + 平台适配补充"格式，并标注来源与版本。
2. 以下内容不得因平台限制删减：安全条款、禁止事项、升级条件、证据要求、提示词注入防护。
3. 每个实例绑定：`agent_id`、`prompt_ref`、`core_release`、`adapter_version`。
4. 实例命名：`qoder-{{project_id}}-<agent_id>`（例如 `qoder-PROJ001-cto`）。
5. 平台差异只写在 `PLATFORM` 说明段，不修改 CORE。

## 3. 角色装配步骤

| 步骤 | 操作 | 验证 | 状态 |
| --- | --- | --- | --- |
| 1 | 在 Qoder 打开项目工作区，确认 git 状态安全（必要时备份） | 项目文件与终端可用 | TO_VERIFY |
| 2 | 找到角色/Agent 创建或配置入口 | 可配置名称、提示词、工具权限 | TO_VERIFY |
| 3 | 装配 CTO：`prompts/master/cto-master-prompt.md` + `platforms/qoder/cto-init-prompt.md` | 10 个章节 + 平台初始化指令齐全 | TO_VERIFY |
| 4 | 实例名：`qoder-{{project_id}}-cto` | 命名符合约定 | TO_VERIFY |
| 5 | 配置工具权限（`tool-permissions.md`）：先只读，再按任务放开白名单 | 默认只读、无生产凭证 | TO_VERIFY |
| 6 | 装配常驻管理角色（`management-roles.yaml`） | 4 个角色可调用 | TO_VERIFY |
| 7 | 按需装配专业角色（`specialist-roles.yaml`） | 仅创建有任务支撑的角色 | TO_VERIFY |
| 8 | 配置项目规则（`project-rules.md`） | 引用 CORE 版本，未放宽安全条款 | TO_VERIFY |
| 9 | 执行 `acceptance-test.md` | 必测项全部 PASS | TO_VERIFY |

## 4. 提示词装配格式

```
[PLATFORM=qoder][CORE={{core_version}}][PROJECT={{project_id}}]
<CORE 提示词原文>
---
<PLATFORM 说明：Qoder 工具权限限制、命令执行规则、工作区与分支要求>
```

## 5. 编码类角色额外要求

- 保留写入前检查 `git status`、不覆盖未提交修改、仅写 `allowed_scope`、自测证据要求。
- 终端命令前核对目标目录/设备；破坏性命令一律 L2/L3 审批。
- 依赖安装、共享配置修改属 L2。

## 6. 版本锁定

装配完成后按 `templates/project-init.md` 生成初始化记录并归档，注明 `TO_VERIFY` 项与降级措施。
