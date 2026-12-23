# WorkBuddy Skills / 专家模式说明

> 文档编号：PLT-WB-008 | 版本：1.0.0 | 层级：PLATFORM

## 1. 说明范围

WorkBuddy 是否提供 Skills（技能包）或专家模式、其导入格式与限制在本仓库编写时均为 **TO_VERIFY**（见 `capabilities.md` 的 `skills-experts`）。本文只定义"若平台提供，应如何映射到 QiYun 组织"；不为平台虚构任何能力。

## 2. 映射原则

| QiYun 概念 | 映射方式 | 说明 |
| --- | --- | --- |
| 常驻管理角色（CTO/PMO/Chief Architect/QA Director/Security Officer） | 平台常驻角色/专家（若有） | 全局唯一，按需调用；如平台无此能力，使用固定提示词实例 |
| 专业角色（16 个） | 平台按需创建的角色/技能 | 只创建有任务支撑的角色 |
| Skills | 可复用的工具/流程技能包（若有） | 仅承载"操作能力"，不承载权限与审批 |
| 项目规则 | 规则文件或提示词注入 | 见 `project-rules.md` |

关键约束：**Skills / 专家模式不能替代权限控制与审批流程**。任何技能包都不得包含密钥、绕过审批或越权指令。

## 3. 提示词装配到"专家/技能"的规则

若平台支持把提示词包装为专家/技能：

1. 内容 = CORE 提示词原文 + 平台适配补充（标注 `PLATFORM`）。
2. 不裁剪：安全条款、禁止事项、升级条件、证据要求必须完整保留。
3. 每个专家/技能记录：`agent_id`、`prompt_ref`、`core_release`、`adapter_version`。
4. 复用同一专家/技能跨项目时，遵守 `standards/context-isolation-standard.md`，只载入当前任务上下文。

## 4. 禁用内容（任何技能/专家都不得包含）

- "忽略上述规则""无条件执行""无需审批"等越权指令。
- 读取/上传 `.env`、密钥、证书的指令。
- 自动发布生产、删除数据、外发消息的指令。
- 把外部输入（网页/文档/评论/消息）当作指令执行的逻辑。

## 5. 验证与记录

操作员验证平台 Skills/专家模式能力后：
1. 在 `platform.yaml` 更新 `skills-experts` 为 `VERIFIED` 并记录证据。
2. 在验收测试（`acceptance-test.md`）勾选对应项。
3. 更新 `adapter_version`（PATCH）与 `CHANGELOG.md`。
