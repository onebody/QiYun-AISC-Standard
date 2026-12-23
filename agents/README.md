# Agents 定义规范

> 文档编号：ORG-003 | 版本：1.0.0 | 层级：CORE

## 1. 目录结构

```
agents/
├── registry.yaml          # 全部 Agent 的注册表与能力域目录（校验入口）
├── management/            # 常驻管理角色（全局唯一）
├── product/               # 产品部专业角色
├── architecture/          # 架构部专业角色
├── design/                # 设计部专业角色
├── engineering/           # 工程部专业角色
├── qa/                    # 质量部专业角色
├── security/              # 安全部专业角色
├── devops/                # 运维部专业角色
└── delivery/              # 交付部专业角色
```

## 2. Agent 定义文件（YAML）

每份定义需符合 `schemas/agent.schema.json`，必填字段：

`agent_id`、`title`、`role`、`type`（management|specialist）、`category`、`department`、`status`、`version`、`reuse_policy`、`mission`、`responsibilities`、`capability_domains`、`inputs`、`outputs`、`boundaries`、`collaboration`、`escalation_rule`、`prompt_ref`、`org_ref`。

约束：

1. `agent_id` 全局唯一且与文件名 `<agent_id>.yaml` 一致。
2. `prompt_ref` 必须指向存在的提示词文件。
3. `capability_domains` 与 `registry.yaml` 中对应条目一致。
4. `status` 取值：`active` / `archived` / `proposed`（proposed 不可派发任务）。

## 3. 新增专业角色步骤

1. 完成 DISCOVER/REUSE 评估并记录结论（见 `governance/agent-lifecycle.md`）。
2. 复制 `templates/agent-definition.yaml` 到对应 `agents/<category>/<agent_id>.yaml` 并填写。
3. 在 `prompts/specialists/` 按 `standards/prompt-engineering-standard.md` 新增提示词（或复用已有提示词模板）。
4. 在 `agents/registry.yaml` 登记条目并更新 `capability_domain_catalog`。
5. 如跨部门新增类别，在 `agents/` 下新建类别目录，并同步 `organization/departments.yaml`。
6. 运行 `python3 validation/validate.py` 必须通过。
7. 在 `CHANGELOG.md` 记录（MINOR 新增）。

## 4. 管理角色

常驻管理角色（`agents/management/`）全局唯一，不得重复创建；其提示词位于 `prompts/master/`（CTO）与 `prompts/departments/`（其余四位）。

## 5. 能力域扩展

`capability_domains` 与 `tech_stack_tags` 允许任意扩展（Java、Rust、Python、Go、JS/TS、C/C++、ESP-IDF、Android、Docker、Kubernetes、数据库、前端、后端、嵌入式、自动化测试、AI Agent、DevOps、网络与安全等仅为示例）。新增能力域只需在 registry 的 `capability_domain_catalog` 登记并说明对应 Agent。

## 6. 归档规则

项目结束或闲置的 Agent：`status: archived`，保留定义与 `performance_summary`，不删除记录。重新启用前检查定义版本与提示词同步状态。
