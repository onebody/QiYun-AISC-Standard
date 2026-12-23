# WorkBuddy 初始化流程

> 文档编号：PLT-WB-009 | 版本：1.0.0 | 层级：PLATFORM | 前置：已获取 CORE 发布标签

## 0. 前置检查

- [ ] 已在本地/远端获取公共标准仓库的**发布标签**（如 `v1.0.0`），并确认 `VERSION`、`MANIFEST.json` 与标签一致。
- [ ] 已完成 `python3 validation/validate.py` 且通过。
- [ ] 已确认操作员具备 WorkBuddy 工作区与工具权限配置入口。
- [ ] 未使用不稳定开发分支作为来源（`sync_channel: released-tag-only`）。

## 步骤

### 1. 记录版本锁定
获取标签对应 Commit：`git rev-parse <tag>^{commit}`。记录：公共仓库地址、Release 标签、Git Commit、`platforms/workbuddy/platform.yaml` 的 `adapter_version`、`core_version_tested`。
**验证**：初始化记录中五项齐全。

### 2. 确认平台能力状态
阅读 `platforms/workbuddy/capabilities.md`，逐项确认 `TO_VERIFY`。对未验证能力选择降级方案并记录。
**验证**：初始化记录中列出已确认/待验证能力清单。

### 3. 装配 CTO 实例（首个角色）
在 WorkBuddy 中创建 CTO 实例（创建入口与格式 `TO_VERIFY`）：
- 提示词 = `prompts/master/cto-master-prompt.md` + `platforms/workbuddy/cto-init-prompt.md`
- 实例名：`workbuddy-{{project_id}}-cto`
**验证**：提示词 10 个章节齐全，含平台初始化指令与版本锁定占位符。

### 4. 装配常驻管理角色
按 `management-roles.yaml` 装配 pmo、chief-architect、qa-director、security-officer。
**验证**：4 个角色可调用，提示词与 CORE 原文一致。

### 5. 装配专业角色（按需）
按任务需要从 `specialist-roles.yaml` 实例化，不创建无用角色。
**验证**：每个实例有对应任务/职责支撑，记录实例名与 `agent_id`。

### 6. 配置项目规则
按 `project-rules.md` 写入本地规则（引用 CORE 版本 + 项目约定）；确认本地规则未放宽 CORE。
**验证**：规则文件存在且通过本地自检（降级时说明）。

### 7. 配置工具权限
按 `tool-permissions.md` 设置最小权限；记录各维度可配置性与降级措施。
**验证**：权限配置有文字/截图证据，与最小权限表一致。

### 8. 建立持久化台账
创建任务台账、审批台账、证据目录与版本锁定记录（默认 `.qiyun/`，位置 `TO_VERIFY`）。
**验证**：PMO 可在台账中登记一条测试任务并检索到。

### 9. 执行验收测试
按 `acceptance-test.md` 逐项执行并填写结果与证据。
**验证**：所有必测项通过；未通过项列为遗留并给处置计划。

### 10. 输出初始化记录
按 `templates/project-init.md` 填写并归档；向操作员/CEO 汇报（经 CTO）。
**验证**：记录包含结论（PASS/CONDITIONAL PASS/FAIL）、遗留 `TO_VERIFY`、证据路径。

## 回滚

初始化失败时：删除本次新建的平台实例与本地规则文件，保留初始化记录草稿并注明失败原因；不修改 CORE 仓库。
