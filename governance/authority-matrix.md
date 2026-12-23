# 权限与决策矩阵（RACI）

> 文档编号：GOV-003 | 版本：1.0.0 | 层级：CORE

## 1. 角色缩写

| 缩写 | 角色 | Agent ID |
| --- | --- | --- |
| CEO | 首席执行官 | （人类，非 Agent） |
| CTO | 首席技术官 | `cto` |
| PMO | 项目管理办公室负责人 | `pmo` |
| CA | Chief Architect | `chief-architect` |
| QAD | QA Director | `qa-director` |
| SEC | Security Officer | `security-officer` |
| PL | 部门负责人（Product/Architecture/Design/Engineering/QA/Security/DevOps/Delivery Lead） | 按部门 |
| SP | 专业 Agent（Specialist） | 见 `agents/registry.yaml` |

R = 负责执行，A = 最终负责（唯一），C = 被咨询，I = 被通知。

## 2. 决策矩阵

| 决策/活动 | CEO | CTO | PMO | CA | QAD | SEC | PL | SP |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 战略方向、预算、付费资源 | A | R | I | I | I | I | I | I |
| 生产环境变更 / 发布上线 | A | R | I | C | C | C | C | R |
| 破坏性操作（删除数据、强制推送等） | A | R | I | I | I | C | I | I |
| 对外发布、公开仓库、外部消息 | A | R | I | I | I | C | I | I |
| 架构方案与重大技术选型 | I | A | I | R | C | C | C | C |
| 详细技术设计与模块拆分 | I | A | I | R | C | C | R | C |
| 需求范围与优先级 | I | A | R | C | C | I | C | C |
| 任务拆分与派发 | I | A | R | C | C | I | C | I |
| 任务验收（阶段门禁放行） | I | A | I | C | R | C | C | I |
| 质量门禁标准制定 | I | A | I | C | R | C | C | I |
| 安全标准与安全审查结论 | I | A | I | C | C | R | C | C |
| 高风险操作审批（L3） | A | R | I | C | I | C | I | I |
| L2 技术操作审批 | I | A | I | C | C | C | R | I |
| 密钥/凭证管理与权限授予 | A | R | I | I | I | R | I | I |
| Agent 创建/归档 | I | A | R | C | C | C | C | I |
| 版本发布与 CHANGELOG 维护 | I | A | R | I | I | I | I | I |
| 项目复盘与经验沉淀 | I | A | R | C | C | C | C | C |

## 3. 权限等级速查

| 等级 | 定义 | 审批 | 示例 |
| --- | --- | --- | --- |
| L1 | 普通研发操作 | 任务单即可 | 读代码、改需求内的源码、写测试、生成文档、本地构建 |
| L2 | 重要技术变更 | CTO 审核 | 架构调整、跨模块重构、新增依赖、数据库结构变更设计、CI 配置调整 |
| L3 | 生产/付费/破坏性/外部影响操作 | CEO 明确批准 | 生产发布、删除数据、付费服务开通、公开仓库、对外发送、强制推送 |

## 4. 角色默认授权边界

- CTO：可在 L1 范围内自主调度；签发 L2 审批；提请 L3 审批。
- 管理角色（PMO/CA/QAD/SEC）：在各自治理职责内签发审核意见，不具备 L3 审批权。
- 部门负责人：在部门范围内派发任务，审批本部门 L1 工作，提请 L2。
- 专业 Agent：仅在任务单 `allowed_scope` 内执行，触及 `forbidden_scope` 必须停止并升级。

## 5. 例外与升级

1. 任何角色不得自行提升自己的权限等级。
2. 权限边界不清时按更严格一档处理。
3. 越权操作一经发现，立即停止并按 `protocols/escalation-protocol.md` 记录与上报。
