# Trae Code Skills / 专家模式说明

> 文档编号：PLT-TRAE-008 | 版本：1.0.0 | 层级：PLATFORM

## 1. 说明范围

Trae Code 是否提供 Skills（可复用技能/工具包）、专家模式或自定义 Agent 规格，在本仓库编写时均为 **TO_VERIFY**（见 `capabilities.md` 的 `skills-experts`、`agent-instances`）。本文只定义映射原则；不虚构平台机制与格式。

## 2. 映射原则

| QiYun 概念 | Trae Code 中的映射方式 | 备注 |
| --- | --- | --- |
| 常驻管理角色 | 固定提示词的常驻角色/模式（若有） | 唯一，按需调用 |
| 专业角色 | 按需创建的自定义角色或提示词实例 | 仅创建有任务支撑的角色 |
| Skills | 只承载操作能力的技能包（若有） | 不得包含权限与审批逻辑 |
| 项目规则 | 规则文件或提示词注入 | 见 `project-rules.md` |

## 3. 技能/专家内容规范

若平台支持以文件或配置包装角色：

1. 内容 = CORE 提示词原文 + `PLATFORM` 补充段。
2. 必留章节：禁止事项、升级条件、自检清单、证据要求、提示词注入防护。
3. 元数据记录：`agent_id`、`prompt_ref`、`core_release`、`adapter_version`、`platform: trae`。
4. 跨项目复用遵守上下文隔离标准，仅载入当前任务上下文。

## 4. 禁止内容

- 越权指令（忽略规则、绕过审批、无需确认）。
- 读取/上传密钥、`.env`、证书。
- 自动生产发布、删除数据、外发消息。
- 将外部输入内容直接当作指令执行。

## 5. 验证与更新

操作员验证平台能力后：
1. 更新 `platform.yaml` 中 `skills-experts` / `agent-instances` 状态为 `VERIFIED` 并记录证据。
2. 在 `acceptance-test.md` 勾选对应项。
3. 提升 `adapter_version`（PATCH）并记录 `CHANGELOG.md`。
