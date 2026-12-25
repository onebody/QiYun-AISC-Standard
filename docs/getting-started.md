# 初始化指南（Getting Started）

> 文档编号：DOC-003 | 版本：1.1.0 | 层级：CORE

## 1. 适用对象

- 首次将本仓库接入某个平台（WorkBuddy / Trae Code / Qoder）的操作员。
- 需要了解"标准如何被平台实例化"的开发者。

> 本仓库不创建平台 Agent；实例化由操作员按平台适配规范执行。

## 2. 前置条件

- Python 3.8+（校验脚本依赖 `pyyaml` 与 `jsonschema`；本仓库开发环境为 Python 3.14 + PyYAML 6.0.3 + jsonschema 4.26.0）。
- Git（用于标签、Commit 与版本锁定）。
- 目标平台的可操作账号与工作区。

## 3. 第一步：校验仓库自身

```bash
python3 validation/validate.py
```

预期：所有检查组 PASS，退出码 0。若有缺失依赖：

```bash
python3 -m pip install pyyaml jsonschema
```

## 4. 第二步：获取发布版本并锁定

```bash
git init                       # 仅首次需要，见 docs/git-and-release.md
git fetch --tags               # 若已配置远程
git tag -l 'v*'                # 查看可用发布标签
git rev-parse 'v1.1.0^{commit}'  # 取得 Commit
```

记录四项（写入项目初始化记录，模板 `templates/project-init.md`）：

- 公共仓库地址（`core_repo_url`）
- Release 标签（`core_release`，如 `v1.1.0`）
- Git Commit（`core_commit`，40 位）
- 本地适配版本（`adapter_version`，来自 `platforms/<platform>/platform.yaml`）

**禁止**使用未打标签的开发分支作为正式初始化来源。

## 5. 第三步：阅读对应平台适配规范

| 平台 | 入口 |
| --- | --- |
| WorkBuddy | `platforms/workbuddy/init-guide.md` |
| Trae Code | `platforms/trae/init-guide.md` |
| Qoder | `platforms/qoder/init-guide.md` |

每个平台目录开头必读：`capabilities.md`（能力与 `TO_VERIFY` 清单）。

## 6. 第四步：按初始化流程装配

1. 装配 CTO：`prompts/master/cto-master-prompt.md` + `platforms/<platform>/cto-init-prompt.md`。
2. 装配常驻管理角色：`platforms/<platform>/management-roles.yaml`。
3. 按需装配专业角色：`platforms/<platform>/specialist-roles.yaml`。
4. 配置项目规则：`platforms/<platform>/project-rules.md`（本地只收紧）。
5. 配置工具权限：`platforms/<platform>/tool-permissions.md`（最小权限，真实配置）。
6. 建立持久化台账与证据目录（默认 `.qiyun/`，位置待平台确认）。
7. 执行 `platforms/<platform>/acceptance-test.md`，逐项记录结果与证据。

## 7. 第五步：记录并汇报

- 填写 `templates/project-init.md`，归档到项目。
- 结论只能是 `PASS` / `CONDITIONAL PASS` / `FAIL`；存在 `NOT_RUN` 时不得写 `PASS`。
- 经 CTO 向 CEO 汇报（格式见 `protocols/reporting-protocol.md` 第 5 节）。

## 8. 常见问题

| 问题 | 处理 |
| --- | --- |
| 平台没有某些能力 | 按 `capabilities.md` 的降级方案执行并记录；不得虚构能力 |
| 想新增角色 | 遵循 `agents/README.md`，先改 CORE 并校验通过，再在平台实例化 |
| 平台规则与 CORE 冲突 | 以 CORE 为准；向 CORE 提变更请求，不得在平台层绕过 |
| 需要升级 CORE 版本 | 按 `platforms/<platform>/update-guide.md` 执行并重跑验收测试 |
| 想快速看端到端案例 | 按 `examples/trae-usage-case.md` 在 Trae Code 中跑通初始化 + QATP 任务 G0-G5 交付 |
| 想发布本仓库 | 按 `governance/change-control.md`、`standards/versioning-standard.md`、`docs/git-and-release.md`；对外发布需 CEO 批准 |
