# WorkBuddy Agent 配置规范

> 文档编号：PLT-WB-002 | 版本：1.0.0 | 层级：PLATFORM

## 1. 目标

指导操作员把 CORE 标准中的角色定义与提示词装配为 WorkBuddy 中可运行的 Agent 实例。**本规范不假设 WorkBuddy 的具体配置文件格式或路径**；所有平台落位步骤标记 `TO_VERIFY`，需操作员按平台实际界面/文档确认。

## 2. 配置原则

1. 实例化只"引用" CORE 文件，不复制改写；如平台必须粘贴文本，则粘贴内容由 CORE 文件原文 + 平台说明组成，并记录来源文件与版本。
2. 角色边界、禁止事项、升级条件、证据要求不得因平台限制而删减。
3. 每个实例必须绑定：`agent_id`（CORE 角色 ID）、`prompt_ref`（CORE 提示词路径）、`core_release`、`adapter_version`。
4. 实例命名约定：`{{platform}}-{{project_id}}-{{agent_id}}`（例如 `workbuddy-PROJ001-cto`）。
5. 普通项目不修改 CORE；平台差异只在平台说明章节（标注 `PLATFORM`）。

## 3. 角色装配步骤

| 步骤 | 操作 | 验证 | 状态 |
| --- | --- | --- | --- |
| 1 | 打开 WorkBuddy 并进入项目工作区 | 工作区路径与本地仓库一致 | TO_VERIFY |
| 2 | 找到创建/配置 Agent（或等价角色入口） | 能看到 Agent 名称、指令/提示词、工具权限字段 | TO_VERIFY |
| 3 | 粘贴 `prompts/master/cto-master-prompt.md` + 平台初始化提示词 | 提示词包含全部 10 个章节 | TO_VERIFY |
| 4 | 填写角色名称：`{{platform}}-{{project_id}}-cto` | 名称与约定一致 | TO_VERIFY |
| 5 | 配置工具权限（见 `tool-permissions.md`） | 按 L1 默认最小权限配置 | TO_VERIFY |
| 6 | 装配常驻管理角色（见 `management-roles.yaml`） | 4 个管理角色可调用 | TO_VERIFY |
| 7 | 按项目需要装配专业角色（见 `specialist-roles.yaml`） | 仅创建有任务支撑的角色 | TO_VERIFY |
| 8 | 装配项目规则（见 `project-rules.md`） | 规则引用 CORE 版本 | TO_VERIFY |
| 9 | 执行 `acceptance-test.md` 验收测试 | 全部必测项 PASS | TO_VERIFY |

## 4. 提示词装配格式（嵌入模板）

当平台需要单一文本字段时，按以下顺序拼装：

```
[PLATFORM=workbuddy][CORE={{core_version}}][PROJECT={{project_id}}]
<CORE 提示词原文：prompts/.../xxx.md>
---
<PLATFORM 适配说明：本平台的工具权限限制、可用入口、注意事项（来自 platforms/workbuddy/*.md）>
```

## 5. 版本锁定

初始化完成后必须生成项目初始化记录（按 `templates/project-init.md`），写入：公共仓库地址、Release 标签、Git Commit、`adapter_version`、`core_version_tested`、验收测试结果。

## 6. 变更

角色提示词或配置变更必须走 `update-guide.md` 同步流程；禁止在 WorkBuddy 内直接修改 CORE 原文而不更新版本记录。
