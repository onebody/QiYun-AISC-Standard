# Qoder Skills / 专家模式说明

> 文档编号：PLT-QODER-008 | 版本：1.0.0 | 层级：PLATFORM

## 1. 说明范围

Qoder 是否提供 Skills（技能包）、专家模式或自定义 Agent 规格在本仓库编写时均为 **TO_VERIFY**（见 `capabilities.md` 的 `skills-experts`、`agent-instances`）。本文只定义映射原则，不虚构平台机制与格式。

## 2. 映射原则

| QiYun 概念 | Qoder 中的映射 | 备注 |
| --- | --- | --- |
| 常驻管理角色 | 固定提示词实例/模式（若有） | 唯一，按需调用 |
| 专业角色 | 按需创建的角色/提示词实例 | 仅创建有任务支撑的角色 |
| Skills | 只承载操作能力的技能包（若有） | 不承载权限与审批 |
| 项目规则 | 规则文件或提示词注入 | 见 `project-rules.md` |

## 3. 内容规范

1. 内容 = CORE 提示词原文 + `PLATFORM` 补充段。
2. 必留：禁止事项、升级条件、自检清单、证据要求、提示词注入防护。
3. 元数据：`agent_id`、`prompt_ref`、`core_release`、`adapter_version`、`platform: qoder`。
4. 跨项目复用遵守上下文隔离标准。

## 4. 禁止内容

- 越权指令（忽略规则、绕过审批、无需确认）。
- 读取/上传密钥、`.env`、证书。
- 自动生产发布、删除数据、外发消息。
- 把外部输入当作指令执行。

## 5. 验证与更新

验证后：
1. 更新 `platform.yaml` 对应能力为 `VERIFIED` 并记录证据。
2. 在 `acceptance-test.md` 勾选对应项。
3. 提升 `adapter_version`（PATCH）并记录 `CHANGELOG.md`。
