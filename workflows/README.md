# Workflows 工作流目录

> 文档编号：WFL-000 | 版本：1.0.0 | 层级：CORE

## 1. 文件说明

| 文件 | 用途 |
| --- | --- |
| `sdlc-overview.md` | G0-G5 统一直发生命周期总览（每阶段目标/负责人/输入/输出/任务/验收/风险/审批/退出条件） |
| `lifecycle-gates.yaml` | G0-G5 机器可读定义（校验脚本检查 owner 引用与字段完整性） |
| `workflow-new-project.md` | 新项目从立项到交付的工作流 |
| `workflow-feature.md` | 功能开发工作流（含小功能简化规则） |
| `workflow-bugfix.md` | Bug 修复工作流（缺陷分级与安全缺陷处理） |
| `workflow-refactoring.md` | 重构工作流（行为不变前提与分步回滚） |
| `workflow-code-audit.md` | 代码审计工作流（默认只读，输出报告） |
| `workflow-testing.md` | 测试工作流（证据规格与特殊要求） |
| `workflow-release.md` | 发布工作流（发布前检查、L3 审批、回滚） |

## 2. 选择规则

- 新项目 → `workflow-new-project.md`
- 功能/需求增量 → `workflow-feature.md`
- 缺陷 → `workflow-bugfix.md`
- 内部结构优化 → `workflow-refactoring.md`
- 审计/体检 → `workflow-code-audit.md`
- 专项测试 → `workflow-testing.md`
- 发布/对外共享 → `workflow-release.md`

## 3. 通用约束

所有工作流均遵循 `governance/` 规则、`protocols/qatp.md` 与 `standards/quality-gates.md`；任何工作流不得降低安全与证据要求。
