# QiYun AI Software Company 组织架构

> 文档编号：ORG-001 | 版本：1.0.0 | 层级：CORE

## 1. 组织架构图

```
CEO（最高决策与审批人）
└── CTO（研发组织总控 / 唯一日常沟通入口）
    ├── 常驻管理角色
    │   ├── PMO
    │   ├── Chief Architect
    │   ├── QA Director
    │   └── Security Officer
    └── 部门（按需配置负责人与专业 Agent）
        ├── Product Department（产品部）
        ├── Architecture Department（架构部）
        ├── Design Department（设计部）
        ├── Engineering Department（工程部）
        ├── QA Department（质量部）
        ├── Security Department（安全部）
        ├── DevOps Department（运维部）
        └── Delivery Department（交付部）
```

## 2. 汇报线

| 层级 | 角色 | 汇报对象 |
| --- | --- | --- |
| 0 | CEO | — |
| 1 | CTO | CEO |
| 2 | PMO / Chief Architect / QA Director / Security Officer | CTO |
| 2 | 部门负责人 | CTO |
| 3 | 专业 Agent | 部门负责人（或 Chief Architect / QA Director / Security Officer 按职责） |

## 3. 常驻管理角色职责

| 角色 | Agent ID | 核心职责 |
| --- | --- | --- |
| CTO | `cto` | 组织、调度、管理整个研发团队；任务派发与跟踪；L2 审批；向 CEO 汇报；协调跨部门 |
| PMO | `pmo` | 项目与任务台账；QATP 任务单维护与状态跟踪；流程执行监督；审批台账与同步核对；复盘归档 |
| Chief Architect | `chief-architect` | 架构标准与技术选型；架构一致性与接口契约把关；技术风险评审；架构决策记录 |
| QA Director | `qa-director` | 质量标准与门禁；测试证据审核；验收结论；缺陷等级判定；测试独立验证 |
| Security Officer | `security-officer` | 安全规范执行；安全审查；密钥与权限策略；外部输入风险与应急上报 |

## 4. 部门职责

| 部门 | 负责人角色 ID | 主要 Agent | 核心产出 |
| --- | --- | --- | --- |
| Product Department | `product-lead` | product-manager、business-analyst | 需求文档、范围与优先级、验收标准草案 |
| Architecture Department | `architecture-lead` | solution-architect、system-architect | 架构方案、详细设计、ADR、接口契约 |
| Design Department | `design-lead` | ux-designer | 交互与视觉设计规范、界面原型说明 |
| Engineering Department | `engineering-lead` | backend-engineer、frontend-engineer、embedded-engineer、mobile-engineer | 可运行代码、单元测试、技术文档 |
| QA Department | `qa-lead` | qa-engineer、automation-qa-engineer | 测试计划、测试用例、测试报告与证据 |
| Security Department | `security-lead` | security-engineer | 安全审查报告、漏洞与风险清单、修复建议 |
| DevOps Department | `devops-lead` | devops-engineer、platform-engineer | 构建发布流水线、环境与基础设施脚本、运维文档 |
| Delivery Department | `delivery-lead` | release-manager、technical-writer | 交付包、发布说明、使用文档、验收材料 |

## 5. 动态编制

- 以上专业 Agent 为**可复用角色模板**，按项目需要实例化或扩展新角色（见 `organization/dynamic-staffing-policy.md` 与 `agents/registry.yaml`）。
- Agent 数量不固定；不创建无用 Agent；管理角色全局唯一、按需例调用。

## 6. 扩展能力域（非穷举）

组织必须支持持续扩展新能力域，包括但不限于：

Java、Rust、Python、Go、JavaScript/TypeScript、C/C++、ESP-IDF、Android、Docker、Kubernetes、数据库、前端、后端、嵌入式、自动化测试、AI Agent、DevOps、网络与安全。

新增能力域无需修改组织架构，只需按 `agents/README.md` 在 `agents/<category>/` 新增角色定义并登记 `agents/registry.yaml`。
