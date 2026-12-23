# Trae Code 平台能力说明

> 文档编号：PLT-TRAE-001 | 版本：1.0.0 | 层级：PLATFORM | 适配版本：1.0.0 | CORE：1.0.0

## 1. 平台定位（适配层视角）

Trae Code 作为编码向的 AI 研发平台，承载 QiYun 团队的代码实现、测试执行、代码审查与交付协作。本目录只定义"把 CORE 标准落到 Trae Code"的适配规范，不定义平台私有 API 或内置功能。

## 2. 状态说明

本适配层编写时**未在 Trae Code 内实测平台能力**，平台特异性能力默认 `TO_VERIFY`。标记含义：

- `VERIFIED`：已在平台内验证并留证据（当前无）。
- `ASSUMED`：合理假设、待验证（当前无）。
- `TO_VERIFY`：未验证，不得当作已确认能力；使用前按验证方法确认并更新 `platform.yaml`。

**不得虚构 Trae Code 的文件格式、配置路径、Agent 规格或 API。**

## 3. 能力清单（与 `platform.yaml` 对应）

| 能力 ID | 能力 | 状态 | 未验证/不可用时的降级 |
| --- | --- | --- | --- |
| `agent-instances` | Agent 实例/角色创建 | TO_VERIFY | 以提示词文件 + 会话上下文配置角色；由操作员按任务切换 |
| `rules-files` | 项目规则文件机制 | TO_VERIFY | 将规则文本并入角色提示词前部，并记录"规则降级" |
| `tool-permissions` | 终端/工具权限控制 | TO_VERIFY | 人工确认执行命令；用独立工作区与系统权限收紧 |
| `skills-experts` | Skills / 专家模式 | TO_VERIFY | 以提示词 + 清单文件替代；不假定技能包导入能力 |
| `workspace-isolation` | 工作区/分支/并行隔离 | TO_VERIFY | 并行写任务强制串行；独立目录 + 独立分支 |
| `task-persistence` | 任务记录持久化 | TO_VERIFY | 落盘到项目 `.qiyun/tasks/`，PMO 维护 |
| `subagent-delegation` | 多 Agent/子任务委派 | TO_VERIFY | 由操作员按任务单切换角色，CTO 记录派工 |
| `model-parameters` | 模型与上下文配置 | TO_VERIFY | 细分任务、控制单任务上下文与写入范围 |

## 4. 编码类重点风险（Trae Code 场景）

1. **终端命令风险**：编码 Agent 常具备命令执行能力，必须按 `tool-permissions.md` 限制；生产与破坏性命令需 L3 审批。
2. **覆盖用户代码风险**：写入前必须检查工作区 `git status` 与未跟踪文件（GR-15），不得覆盖用户未提交修改。
3. **依赖安装风险**：安装依赖属 L2，需 CTO 审核；不得写入密钥。
4. **并行冲突风险**：多任务共享工作区时必须显式文件边界与串行保护（GR-07、GR-08）。

## 5. 验证与更新

验证任一 `TO_VERIFY` 项后：更新 `platform.yaml` 中对应 `status` 为 `VERIFIED`、`notes`/`verification_method` 记录证据，提升 `adapter_version`（PATCH）并在 `CHANGELOG.md` 记录。
