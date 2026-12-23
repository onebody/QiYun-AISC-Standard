# Trae Code 初始化流程

> 文档编号：PLT-TRAE-009 | 版本：1.0.0 | 层级：PLATFORM | 前置：已获取 CORE 发布标签

## 0. 前置检查

- [ ] 已获取公共标准仓库的**发布标签**（如 `v1.0.0`），并与 `VERSION`、`MANIFEST.json` 一致。
- [ ] `python3 validation/validate.py` 通过。
- [ ] 项目工作区状态已知：`git status`（存在用户未提交修改时先备份或请示，不得覆盖）。
- [ ] 操作员可访问 Trae Code 的角色/规则/工具权限配置入口。

## 步骤

### 1. 记录版本锁定
`git rev-parse <tag>^{commit}` 取得 Commit；记录：仓库地址、Release 标签、Git Commit、`platforms/trae/platform.yaml` 的 `adapter_version`、`core_version_tested`。
**验证**：五项齐全。

### 2. 确认能力状态
阅读 `platforms/trae/capabilities.md`，确认所有 `TO_VERIFY` 项及降级方案。
**验证**：初始化记录列出能力清单与降级措施。

### 3. 装配 CTO 实例
- 提示词 = `prompts/master/cto-master-prompt.md` + `platforms/trae/cto-init-prompt.md`
- 实例名：`trae-{{project_id}}-cto`
- 创建入口与配置格式为 `TO_VERIFY`，按平台实际界面确认。
**验证**：提示词 10 个章节 + 平台初始化指令齐全。

### 4. 装配常驻管理角色
按 `management-roles.yaml` 装配 pmo、chief-architect、qa-director、security-officer。
**验证**：4 个角色可调用，提示词引用 CORE 原文。

### 5. 装配专业角色（按需）
按任务需要从 `specialist-roles.yaml` 实例化；不创建无用角色。
**验证**：每个实例有任务支撑，记录 `agent_id` 与实例名。

### 6. 配置项目规则
按 `project-rules.md` 写入本地规则；确认未放宽 CORE。
**验证**：规则文件存在；降级时已记录。

### 7. 配置工具权限
按 `tool-permissions.md` 设置：默认只读、白名单写入、无生产凭证、终端破坏性命令需确认。
**验证**：权限配置有证据记录，与最小权限矩阵一致。

### 8. 建立台账
任务台账、审批台账、证据目录、版本锁定记录（默认 `.qiyun/`，位置 `TO_VERIFY`）。
**验证**：PMO 可登记并检索一条测试任务。

### 9. 执行验收测试
按 `acceptance-test.md` 逐项执行并填写结果与证据。
**验证**：必测项全部 PASS；未通过项列为遗留并说明处置。

### 10. 输出初始化记录
按 `templates/project-init.md` 填写并归档；经 CTO 向操作员/CEO 汇报。
**验证**：记录含结论、遗留 `TO_VERIFY`、证据路径。

## 回滚

初始化失败：移除本次创建的平台配置/角色实例与本地规则文件，保留初始化记录草稿并说明失败原因；不修改 CORE 仓库。
