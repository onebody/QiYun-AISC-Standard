# Qoder 平台能力说明

> 文档编号：PLT-QODER-001 | 版本：1.0.0 | 层级：PLATFORM | 适配版本：1.0.0 | CORE：1.0.0

## 1. 平台定位（适配层视角）

Qoder 作为编码向 AI 研发平台，承载 QiYun 团队的代码实现、测试、审查与交付协作。本目录只定义"将 CORE 标准落到 Qoder"的适配规范，不定义 Qoder 私有 API、配置文件或内置功能。

## 2. 状态说明

本适配层编写时**未在 Qoder 内实测平台能力**，平台特异性能力默认 `TO_VERIFY`：

- `VERIFIED`：已在平台内验证并留证据（当前无）。
- `ASSUMED`：合理假设、待验证（当前无）。
- `TO_VERIFY`：未验证，不得当作已确认能力；使用前按验证方法确认并更新 `platform.yaml`。

**不得虚构 Qoder 的功能、文件格式或 API。**

## 3. 能力清单（与 `platform.yaml` 对应）

| 能力 ID | 能力 | 状态 | 未验证/不可用时的降级 |
| --- | --- | --- | --- |
| `agent-instances` | Agent 实例/角色创建 | TO_VERIFY | 用提示词文件 + 会话配置替代；操作员按任务切换角色 |
| `rules-files` | 项目规则文件机制 | TO_VERIFY | 规则文本并入角色提示词前部，记录"规则降级" |
| `tool-permissions` | 工具/命令权限控制 | TO_VERIFY | 人工确认命令；独立目录、系统权限收紧 |
| `skills-experts` | Skills / 专家模式 | TO_VERIFY | 用提示词 + 清单文件替代，不假定技能导入 |
| `workspace-isolation` | 工作区/分支隔离 | TO_VERIFY | 并行写任务强制串行；独立目录 + 分支 |
| `task-persistence` | 任务记录持久化 | TO_VERIFY | 项目 `.qiyun/tasks/` 落盘，PMO 维护 |
| `subagent-delegation` | 多 Agent/子任务委派 | TO_VERIFY | 操作员按任务单切换角色，CTO 记录派工 |
| `model-parameters` | 模型与上下文配置 | TO_VERIFY | 细分任务、控制上下文与写入范围 |

## 4. Qoder 场景重点风险

1. **命令执行**：编码 Agent 的终端能力必须按 `tool-permissions.md` 收紧，破坏性命令需审批。
2. **工作区覆盖**：写入前检查 `git status` 与未跟踪文件，禁止覆盖用户未提交修改（GR-15）。
3. **依赖与外网**：新增依赖与外部访问属 L2，需 CTO 审核；禁止在代码/日志写入密钥。
4. **并行冲突**：共享工作区时声明文件边界，冲突时串行（GR-07/GR-08）。

## 5. 验证与更新

任一 `TO_VERIFY` 验证后：更新 `platform.yaml` 对应项为 `VERIFIED`，记录证据（路径/截图说明/日期），提升 `adapter_version`（PATCH）并在 `CHANGELOG.md` 记录。
