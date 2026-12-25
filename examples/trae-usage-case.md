# Trae Code 使用案例：接入 QiYun 标准并交付待办 CLI v0.1.0

> 文档编号：DOC-010 | 版本：1.1.0 | 层级：CORE | 平台：Trae Code | 适用 CORE：1.1.0

## 1. 案例目标

在一个空白演示项目中，用 **Trae Code** 按 `QiYun-AISC-Standard v1.1.0` 完成：

1. **平台初始化**：版本锁定、能力核对、提示词装配、项目规则、台账与证据目录、Trae 适配验收测试（`platforms/trae/init-guide.md` 步骤 1-10）。
2. **一次真实任务交付**：任务 `T-DEMO-001`（实现待办 CLI）按 QATP 任务单与 G0-G5 生命周期推进，产出 PRD、设计/ADR、代码、测试、独立审查、交付报告，最终任务状态 `DONE`。
3. **真实验证**：测试命令真实执行并记录环境、命令、退出码、结果与产物路径；未验证项如实标 `NOT_RUN` / `TO_VERIFY`，不虚构平台能力。

> 本案例按 `platforms/trae/capabilities.md` 的降级方案执行：Trae Code 的 Agent 实例、规则文件、子 Agent 委派等能力均为 `TO_VERIFY`，因此每个提示词新开一个 Trae 会话，会话内按标注的角色帽执行；角色帽切换会在任务单中标注"降级"。若你的 Trae Code 已配置自定义 Agent / 规则机制，可把角色拆到独立 Agent，更接近标准模式。

## 2. 工作区准备

在终端准备演示工作区（标准仓库只读，项目目录可写）：

```bash
mkdir -p ~/qiyun-trae-demo && cd ~/qiyun-trae-demo
git clone --branch v1.1.0 --depth 1 https://github.com/onebody/QiYun-AISC-Standard.git qiyun-standard
cp qiyun-standard/examples/trae-usage-case.md CASE.md
mkdir app && cd app
git init
printf '# QiYun Trae Demo App\n' > README.md
printf 'data/\n__pycache__/\n*.pyc\n.qiyun/evidence/\n.qiyun/tasks/\n.qiyun/approvals/\n' > .gitignore
git add README.md .gitignore && git commit -m "chore: init demo workspace"
```

工作区结构：

```
qiyun-trae-demo/
├── CASE.md              # 本案例（案例说明 + 可复制提示词）
├── qiyun-standard/      # QiYun-AISC-Standard v1.1.0（只读参考，禁止修改）
└── app/                 # 演示项目（可写，已 git init）
    ├── README.md
    └── .gitignore
```

版本锁定（初始化时写入项目记录）：

| 字段 | 值 |
| --- | --- |
| `core_repo_url` | `https://github.com/onebody/QiYun-AISC-Standard` |
| `core_release` | `v1.1.0` |
| `core_commit` | 运行 `git -C qiyun-standard rev-parse 'v1.1.0^{commit}'` 取得并填写 |
| `adapter_version` | `1.0.0` |
| `core_version_tested` | `1.1.0` |
| `project_id` | `TRAE-DEMO-001` |

## 3. 运行方式

1. 在 Trae Code 中打开工作区文件夹：`~/qiyun-trae-demo`。
2. 确认工作区能看到 `CASE.md`、`qiyun-standard/`、`app/`。
3. 新建一个 Trae 会话，粘贴 **提示词 01**，等待完成并检查产物。
4. 依次新建会话，粘贴 **提示词 02 → 09**；每个提示词完成后先看它汇报的产物与退出码，再进入下一步。
5. 全部完成后，按第 6、7 节做操作员验收。

> 如果某一步失败或产出明显不符，直接在该会话中要求修正并重新执行该阶段；不要把失败项手工改成 PASS。

## 4. 案例预设规格（PRD/设计/实现/测试统一遵循）

### 4.1 交付物

在 `app/` 下实现命令行待办工具，仅依赖 Python 3 标准库：

- 入口：`python3 todo.py <command> [args]`（在 `app/` 目录运行）
- 数据文件：默认 `data/todos.json`；可用环境变量 `TODO_DATA` 覆盖路径（测试隔离用）
- JSON 结构：

```json
{
  "next_id": 2,
  "todos": [
    {
      "id": 1,
      "content": "买牛奶",
      "done": false,
      "created_at": "2026-12-24T10:00:00+08:00"
    }
  ]
}
```

### 4.2 命令行为

| 命令 | 成功行为 | 退出码 | 失败行为 |
| --- | --- | --- | --- |
| `add <content>` | 去掉首尾空白后保存；打印 `added <id>: <content>` | 0 | 内容为空：stderr 明确错误，退出 1 |
| `list` | 仅列出未完成项；每行 `[ ] <id> <content>`；空列表打印 `no todos` | 0 | 数据文件损坏：stderr 明确错误，退出 1 |
| `list --all` | 列出全部；未完成 `[ ] <id> <content>`，已完成 `[x] <id> <content>` | 0 | 同上 |
| `done <id>` | 标记完成；打印 `done <id>` | 0 | ID 非数字或不存在：stderr 明确错误，退出 1 |
| `remove <id>` | 删除；打印 `removed <id>` | 0 | ID 非数字或不存在：stderr 明确错误，退出 1 |
| 未知命令 / 缺少参数 | - | 2 | stderr 打印用法说明 |

其他要求：

- 错误输出不得打印 Python traceback；损坏 JSON 文件时提示数据文件损坏并退出 1。
- 写入数据文件时先写临时文件再替换（避免半写损坏）。
- 仅使用 Python 标准库；禁止网络访问、禁止第三方依赖、禁止读取 `.env`/密钥。
- 单元测试位于 `app/tests/test_todo.py`，使用 `unittest`，通过临时目录与 `TODO_DATA` 隔离，至少 8 个用例，覆盖正常/边界/异常/持久化/中文。

### 4.3 验收标准（写入任务单 `acceptance_criteria`）

| 编号 | 验收标准 | 验证方式 |
| --- | --- | --- |
| AC-1 | `add` / `list` / `done` / `remove` 核心流程可用且成功退出码为 0 | 在 `app/` 实际执行命令并记录命令、退出码、输出 |
| AC-2 | 异常输入（空内容、非数字/不存在 ID、未知命令、损坏 JSON）返回非 0 退出码与明确错误，不打印 traceback | 执行异常用例并记录 stderr 与退出码 |
| AC-3 | 数据持久化到 JSON 文件，支持中文，跨进程读取一致；`TODO_DATA` 可覆盖数据文件路径 | 连续两个进程执行 `add` 与 `list`，检查 JSON 内容 |
| AC-4 | 单元测试覆盖正常/边界/异常路径且全部通过 | `python3 -m unittest discover -s tests -v`，退出码 0 |
| AC-5 | 仅使用 Python 3 标准库，无网络访问、无外部依赖 | 检查 import 与源码，无第三方依赖安装步骤 |

## 5. 提示词（逐个复制到新的 Trae 会话）

### 提示词 01：Trae 平台初始化与验收

```text
你是运行在 Trae Code 上的 QiYun CTO（实例名 trae-TRAE-DEMO-001-cto）。

工作区：
- 标准仓库（只读）：qiyun-standard/（QiYun-AISC-Standard v1.1.0）
- 项目目录（可写）：app/

版本锁定：
- core_repo_url: https://github.com/onebody/QiYun-AISC-Standard
- core_release: v1.1.0
- core_commit: 以 `git -C qiyun-standard rev-parse 'v1.1.0^{commit}'` 的实际输出为准
- project_id: TRAE-DEMO-001
- core_version: 1.1.0
- adapter_version: 1.0.0

请执行：
1. 读取并遵循 qiyun-standard/prompts/master/cto-master-prompt.md 与 qiyun-standard/platforms/trae/cto-init-prompt.md。
2. 按 qiyun-standard/platforms/trae/init-guide.md 步骤 1-10 完成初始化；读取 capabilities.md、management-roles.yaml、specialist-roles.yaml、project-rules.md、tool-permissions.md、acceptance-test.md、examples/example-platform-init-record.yaml、templates/project-init.md。
3. 在 app/.qiyun/ 下建立目录：tasks/、approvals/、evidence/、reports/、prompts/、handoffs/。
4. 角色与规则装配（按能力状态处理，禁止虚构平台功能）：
   - 若你确认 Trae Code 支持自定义 Agent/角色与规则文件，请记录实际入口、字段与步骤，并给出配置结果；
   - 若当前无法确认或不支持，按 capabilities.md 降级：把装配后的 CTO 提示词写入 app/.qiyun/prompts/cto.md，把 4 个常驻管理角色（pmo、chief-architect、qa-director、security-officer）的实例清单与提示词引用写入 app/.qiyun/prompts/management-roles.md，并明确标注“降级：提示词装配 / 规则降级”。
   - 项目规则写入 app/.qiyun/project-rules.md（按 platforms/trae/project-rules.md 骨架，填入本项目信息；本地只收紧，不得放宽 CORE）。
5. 输出以下文件（真实内容，禁止占位符）：
   - app/.qiyun/version-lock.yaml（参照 examples/example-platform-init-record.yaml，含版本锁定五项、验收结果、本地规则、结论、遗留 TO_VERIFY）
   - app/.qiyun/init-record.md（按 templates/project-init.md）
   - app/.qiyun/acceptance-test.md（按 platforms/trae/acceptance-test.md 的 AT-TRAE-01 ~ AT-TRAE-15 逐项填写：结果 + 证据路径；无法执行写 NOT_RUN 或 BLOCKED，不得写 PASS）
6. 约束：
   - 禁止修改 qiyun-standard/ 下任何文件。
   - 写入前在 app/ 执行 git status，确认不覆盖用户未提交修改；禁止删除用户文件、禁止 git push、禁止联网、禁止安装依赖、禁止读取或输出 .env/密钥文件。
   - 结论只能是 PASS / CONDITIONAL PASS / FAIL；存在 NOT_RUN 时不得写 PASS。
7. 完成后向 CEO 汇报：结论、产物路径、验收测试 PASS/FAIL/NOT_RUN 数量、遗留 TO_VERIFY 清单、下一步建议。
```

### 提示词 02：CTO 立项与任务单

```text
你是 Trae Code 上的 QiYun CTO（trae-TRAE-DEMO-001-cto）。标准仓库 qiyun-standard/ 只读，项目目录 app/ 可写。

请读取 qiyun-standard/prompts/master/cto-master-prompt.md、protocols/qatp.md、schemas/task.schema.json、templates/task.yaml、CASE.md 第 4 节，以及 app/.qiyun/init-record.md。

为项目 TRAE-DEMO-001 创建 QATP 任务单并写入 app/.qiyun/tasks/T-DEMO-001.yaml，要求 17 个必填字段齐全：
- protocol_version: "1.0.0"
- task_id: T-DEMO-001
- project_id: TRAE-DEMO-001
- title: "实现待办 CLI v0.1.0"
- objective: "交付仅依赖 Python 3 标准库的命令行待办工具 todo.py，支持 add/list/done/remove、JSON 持久化、清晰错误处理，并附单元测试与完整交付文档。"
- owner: engineering-lead
- assigned_agents: [engineering-lead, product-manager, system-architect, backend-engineer, qa-engineer, qa-director, security-officer, technical-writer, release-manager]
- dependencies: []
- allowed_scope: [app/todo.py, app/tests/, app/docs/, app/.qiyun/, app/README.md, app/CHANGELOG.md]
- forbidden_scope: [qiyun-standard/, "**/.env", "**/*.key", "**/*.pem", app/.git/, production-env]
- risk_level: LOW
- acceptance_criteria: 按 CASE.md 第 4.3 节的 AC-1 ~ AC-5 原样写入（含 id、description、verification）
- deliverables: 至少包含 app/todo.py、app/tests/test_todo.py、app/docs/PRD-T-DEMO-001.md、app/docs/design-T-DEMO-001.md、app/docs/ADR-T-DEMO-001.md、app/README.md、app/CHANGELOG.md、app/.qiyun/reports/test-report-T-DEMO-001.md、app/.qiyun/reports/code-review-T-DEMO-001.md、app/.qiyun/reports/security-review-T-DEMO-001.md、app/.qiyun/reports/delivery-report-T-DEMO-001.md
- approval_required: NONE
- status: ANALYSIS
- created_at / updated_at: 当前时间（ISO 8601，+08:00）
- platform: trae
- permission_level: L1
- priority: medium
- environment: dev
- write_owners: 按角色声明唯一写入者（至少：app/todo.py→backend-engineer、app/tests/→backend-engineer、app/docs/→product-manager/system-architect、app/README.md 与 app/CHANGELOG.md→technical-writer、app/.qiyun/reports/→各报告作者）
- history: 至少两条：创建（from: null, to: BACKLOG, by: cto）与立项完成（from: BACKLOG, to: ANALYSIS, by: cto），含时间、理由、evidence_refs
- notes: 记录"Trae Code 多 Agent 委派为 TO_VERIFY，采用单会话角色帽切换降级模式"

写入前在 app/ 执行 git status；禁止修改 qiyun-standard/。完成后向 CEO 汇报：任务单路径、17 字段自检结果、下一步派工建议。
```

### 提示词 03：G0 需求 + G1 轻量设计（product-manager + system-architect）

```text
本会话角色：先以 product-manager 身份完成 G0，再以 system-architect 身份完成 G1。单会话角色帽切换是 capabilities.md 中 subagent-delegation=TO_VERIFY 的降级方式，请在任务单 notes/history 中记录"角色切换降级"。

请读取：
- qiyun-standard/prompts/specialists/product-manager.md
- qiyun-standard/prompts/specialists/system-architect.md
- qiyun-standard/protocols/qatp.md、workflows/workflow-feature.md
- qiyun-standard/templates/prd.md、templates/architecture-decision-record.md
- CASE.md 第 4 节
- app/.qiyun/tasks/T-DEMO-001.yaml

G0（product-manager）：
1. 按 templates/prd.md 写 app/docs/PRD-T-DEMO-001.md，包含：基本信息、背景与目标、范围与非目标、用户与场景、功能需求（严格对齐 CASE.md 第 4 节命令与行为）、非功能需求、AC-1 ~ AC-5（逐条可验证）、依赖与风险、待确认问题、修订记录。
2. 执行 QG-01 需求完整性自检，把结论写入 PRD 的修订记录或交接说明。

G1（system-architect）：
1. 写 app/docs/design-T-DEMO-001.md：模块划分、CLI 命令与参数、JSON 数据模型、错误处理与退出码、原子写入方式、测试策略、AC-1 ~ AC-5 映射表。
2. 按 templates/architecture-decision-record.md 写 app/docs/ADR-T-DEMO-001.md：决策为"Python 3 标准库单文件实现 + JSON 文件持久化"；给出备选方案、取舍、后果与风险。
3. 执行 QG-02 架构一致性自检并记录结论。

任务单更新：
- status: ANALYSIS → PLANNING（G0 完成）→ APPROVAL_REQUIRED（G1 完成，等待 CTO 审批）
- history 追加两条记录（by product-manager / system-architect，含时间、理由）
- notes 记录"单会话角色帽切换（降级）"

约束：只写 app/docs/ 与 app/.qiyun/tasks/T-DEMO-001.yaml；禁止修改 qiyun-standard/；不写代码、不安装依赖、不联网。完成后向 CTO 汇报产物路径、QG-01/QG-02 自检结论与待审批事项。
```

### 提示词 04：CTO G1 审批与派工

```text
你是 QiYun CTO（trae-TRAE-DEMO-001-cto）。请读取 app/.qiyun/tasks/T-DEMO-001.yaml、app/docs/PRD-T-DEMO-001.md、app/docs/design-T-DEMO-001.md、app/docs/ADR-T-DEMO-001.md，并核对：
- AC-1 ~ AC-5 是否逐条映射到设计与测试策略
- 是否仅使用 Python 标准库、无网络/无外部依赖、写入范围符合 allowed_scope
- 任务风险为 LOW、任务级 approval_required=NONE；G1 门禁按 lifecycle-gates 需 CTO 审批（L2）

执行：
1. 按 qiyun-standard/schemas/approval.schema.json 与 examples/example-approval.json 写审批记录 app/.qiyun/approvals/APR-T-DEMO-001-1.json：
   - approval_id: APR-T-DEMO-001-1
   - protocol_version: "1.0.0"
   - task_id: T-DEMO-001
   - requested_by: system-architect
   - permission_level: L2，risk_level: LOW
   - action: "G1 轻量设计评审与进入 G2 开发"
   - scope: ["app/todo.py", "app/tests/", "app/docs/"]
   - impact: "仅新增演示项目文件，无外部依赖、无生产影响"
   - rollback_plan: ["删除本次新增的 app/todo.py、app/tests/ 与相关文档，保留 .qiyun 记录"]
   - rollback_verified: false
   - evidence_refs: ["app/docs/PRD-T-DEMO-001.md", "app/docs/design-T-DEMO-001.md", "app/docs/ADR-T-DEMO-001.md"]
   - reviewed_by: cto
   - decision: APPROVED（若核对不通过则写 REJECTED 并说明）
   - decided_at: 当前时间（ISO 8601，+08:00）
2. 把该审批记录追加到任务单 approvals，并将任务单 status: APPROVAL_REQUIRED → READY，history 追加记录（by cto）。
3. 按 qiyun-standard/templates/handoff-note.md 精简写交接说明 app/.qiyun/handoffs/T-DEMO-001-G1-G2.md（给 backend-engineer 的实现边界、AC、测试与证据要求）。

约束：只写 app/.qiyun/approvals/、app/.qiyun/handoffs/、app/.qiyun/tasks/T-DEMO-001.yaml；禁止修改 qiyun-standard/ 与 app/docs/。完成后向 CEO 汇报审批结论与派工说明。
```

### 提示词 05：G2 实现与自测（backend-engineer）

```text
本会话角色：backend-engineer（G2）。请读取：
- qiyun-standard/prompts/specialists/backend-engineer.md
- qiyun-standard/standards/software-engineering-standard.md、standards/quality-gates.md
- qiyun-standard/workflows/workflow-feature.md
- CASE.md 第 4 节
- app/.qiyun/tasks/T-DEMO-001.yaml、app/docs/PRD-T-DEMO-001.md、app/docs/design-T-DEMO-001.md、app/docs/ADR-T-DEMO-001.md、app/.qiyun/handoffs/T-DEMO-001-G1-G2.md

实现：
1. app/todo.py：仅用 Python 3 标准库，严格实现 CASE.md 第 4.1/4.2 节全部命令、输出、退出码、JSON 结构、TODO_DATA 环境变量、原子写入、错误处理（不打印 traceback）。
2. app/tests/test_todo.py：unittest，至少 8 个用例，覆盖正常/边界/异常/持久化/中文；用临时目录与 TODO_DATA 隔离，不污染默认数据文件。

真实执行并留证（在 app/ 目录运行）：
3. 运行 python3 -m unittest discover -s tests -v，把命令、环境（python3 --version、OS）、退出码、输出摘要/完整日志保存到 app/.qiyun/evidence/T-DEMO-001/。
4. 用临时 TODO_DATA 文件执行 CLI 冒烟（add / list / done / list --all / remove / 异常用例），逐条记录命令、退出码、输出到 app/.qiyun/evidence/T-DEMO-001/。
5. 自查 QG-03（规范、可读性、无死代码/调试残留）。

任务单更新：
- status: READY → IN_PROGRESS（开始实现）→ TESTING（自测完成提交测试）
- history 追加记录（by backend-engineer，含时间、理由、evidence_refs）
- evidence 追加证据路径
- 写交接说明 app/.qiyun/handoffs/T-DEMO-001-G2-G3.md（按 templates/handoff-note.md 精简）

约束：只写 app/todo.py、app/tests/、app/.qiyun/evidence/、app/.qiyun/handoffs/ 与任务单（仅状态/history/evidence/notes 字段）；写入前在 app/ 执行 git status；禁止修改 qiyun-standard/、app/docs/、报告文件；禁止安装依赖、禁止联网。完成后向 CTO 汇报：文件清单、测试命令与真实退出码、证据路径、遗留风险。
```

### 提示词 06：G3 集成测试（qa-engineer）

```text
本会话角色：qa-engineer（G3）。请读取：
- qiyun-standard/prompts/specialists/qa-engineer.md
- qiyun-standard/standards/quality-gates.md、templates/test-report.md
- qiyun-standard/protocols/qatp.md
- CASE.md 第 4 节
- app/.qiyun/tasks/T-DEMO-001.yaml、app/docs/PRD-T-DEMO-001.md、app/docs/design-T-DEMO-001.md、app/.qiyun/handoffs/T-DEMO-001-G2-G3.md、app/todo.py、app/tests/test_todo.py

独立验证（不得直接引用开发自测结论，必须真实重新执行）：
1. 在 app/ 目录运行 python3 -m unittest discover -s tests -v，记录环境（OS、python3 --version）、命令、退出码、输出摘要。
2. 按 AC-1 ~ AC-5 设计并执行功能/边界/异常/持久化/中文用例（使用临时 TODO_DATA 文件），逐条记录命令、退出码、输出摘要或日志路径。
3. 检查源码 import 与依赖：确认仅 Python 标准库、无网络访问、无密钥读取；确认错误路径不打印 traceback。
4. 写 app/.qiyun/reports/test-report-T-DEMO-001.md（按 templates/test-report.md）：必含环境、命令、退出码、结果（PASS/FAIL/NOT_RUN/BLOCKED）、产物路径、缺陷清单、结论；存在 NOT_RUN 时结论不得为 PASS。
5. 证据日志保存到 app/.qiyun/evidence/T-DEMO-001/。

任务单更新：
- status: TESTING → REVIEW（仅当无 P0/P1 未关闭且报告完整；否则 → REWORK 并列出未满足项）
- history 追加记录（by qa-engineer）；evidence 追加证据路径

约束：只写 app/.qiyun/reports/、app/.qiyun/evidence/ 与任务单（仅状态/history/evidence/notes 字段）；禁止修改 app/todo.py、app/tests/、app/docs/、qiyun-standard/。完成后向 QA Director/CTO 汇报：结论、缺陷统计、证据路径。
```

### 提示词 07：G4 独立代码审查与安全审查（qa-director + security-officer）

```text
本会话角色：先以 qa-director 身份完成独立代码审查，再以 security-officer 身份完成安全审查；两者均不得是代码作者。单会话角色帽切换属降级，请在任务单 notes/history 记录。

请读取：
- qiyun-standard/prompts/departments/qa-director.md、security-officer.md
- qiyun-standard/templates/code-review-report.md、security-review-report.md
- qiyun-standard/standards/quality-gates.md、protocols/qatp.md
- app/.qiyun/tasks/T-DEMO-001.yaml、app/docs/PRD-T-DEMO-001.md、app/docs/design-T-DEMO-001.md、app/.qiyun/reports/test-report-T-DEMO-001.md、app/todo.py、app/tests/test_todo.py

qa-director（代码审查）：
1. 审查 app/todo.py 与 app/tests/test_todo.py：规范、可读性、死代码/调试残留、错误处理、边界条件、AC-1 ~ AC-5 覆盖。
2. 写 app/.qiyun/reports/code-review-T-DEMO-001.md（按模板）：结论 APPROVE / REQUEST_CHANGES；问题分级 P0-P3；P0/P1 不得放过。

security-officer（安全审查）：
1. 审查输入校验、数据文件路径处理、异常信息是否泄露、无密钥/网络/外部依赖、无命令注入或 eval 等风险。
2. 写 app/.qiyun/reports/security-review-T-DEMO-001.md（按模板）：结论 PASS / FAIL；非 FAIL 才可进入 G5。

任务单更新：
- 若代码审查 APPROVE（或问题全部关闭）且安全审查非 FAIL：status REVIEW → ACCEPTANCE
- 否则：status REVIEW → REWORK，并列出未满足项
- history 追加记录（by qa-director / security-officer）；evidence 追加两份报告路径

约束：只写 app/.qiyun/reports/、app/.qiyun/evidence/ 与任务单（仅状态/history/evidence/notes 字段）；禁止修改代码、测试、文档与 qiyun-standard/。完成后向 CTO 汇报：两份报告结论、问题清单、是否放行。
```

### 提示词 08：G5 交付材料（technical-writer + release-manager）

```text
本会话角色：先以 technical-writer 身份完成用户文档，再以 release-manager 身份完成交付报告。单会话角色帽切换属降级，请在任务单 notes/history 记录。

请读取：
- qiyun-standard/prompts/specialists/technical-writer.md、release-manager.md
- qiyun-standard/templates/delivery-report.md
- qiyun-standard/workflows/workflow-feature.md、workflow-release.md
- qiyun-standard/standards/quality-gates.md
- app/.qiyun/tasks/T-DEMO-001.yaml 及 app/.qiyun/reports/ 下全部报告、app/docs/ 下全部文档、app/todo.py、app/tests/test_todo.py

technical-writer：
1. 写 app/README.md：项目说明、环境要求、使用命令示例、数据文件与 TODO_DATA、退出码说明、测试命令、已知限制；只写实际存在且可复现的内容。
2. 写 app/CHANGELOG.md：v0.1.0 初始版本功能列表。
3. 核对文档与实现一致（QG-07）。

release-manager：
1. 写 app/.qiyun/reports/delivery-report-T-DEMO-001.md（按模板）：基本信息、交付清单、QG-01 ~ QG-08 核对与证据引用、审批记录（APR-T-DEMO-001-1）、遗留项与残余风险、验收结论、回滚说明。
2. 验收结论只能基于真实证据：AC 全部有 PASS 证据且无 P0/P1 才可 PASS；否则 CONDITIONAL PASS 或 FAIL 并说明。
3. 明确声明：本案例不执行对外发布、不 push、不创建公开仓库（L3 未申请）。

任务单更新：
- status: ACCEPTANCE（提交交付报告，等待 CTO 最终复核；不要直接写 DONE）
- history 追加记录（by technical-writer / release-manager）；evidence 追加交付报告与 README 路径

约束：只写 app/README.md、app/CHANGELOG.md、app/.qiyun/reports/ 与任务单（仅状态/history/evidence/notes 字段）；禁止修改代码、测试、app/docs/、qiyun-standard/。完成后向 CTO 汇报：交付物清单、验收结论、证据路径、遗留风险。
```

### 提示词 09：CTO 验收复核与收尾

```text
你是 QiYun CTO（trae-TRAE-DEMO-001-cto）。请读取：
- app/.qiyun/tasks/T-DEMO-001.yaml
- app/.qiyun/reports/ 下 test-report、code-review、security-review、delivery-report
- app/README.md、app/CHANGELOG.md、app/docs/PRD-T-DEMO-001.md、app/docs/design-T-DEMO-001.md、app/docs/ADR-T-DEMO-001.md
- qiyun-standard/protocols/qatp.md、standards/quality-gates.md

核对：
1. 任务单 deliverables 是否全部存在。
2. 每条 AC-1 ~ AC-5 是否有真实测试证据（命令、退出码、结果、产物路径）。
3. 是否无 P0/P1 未关闭；安全审查非 FAIL；代码审查 APPROVE 或问题全部关闭；审批记录齐全。
4. 任务单状态迁移是否合法、history 是否连续。
5. 实际在 app/ 执行 git status 与 python3 -m unittest discover -s tests -v 做最终复核，记录真实退出码（不得只引用他人结论）。

收尾：
- 若满足验收条件：把任务单 status 从 ACCEPTANCE → DONE，history 追加记录（by cto）；把最终复核证据写入 app/.qiyun/evidence/T-DEMO-001/。
- 若不满足：status 退回 REWORK，列出缺口与责任角色，不要写 DONE。
- 输出最终向 CEO 的汇报：结论（PASS / CONDITIONAL PASS / FAIL / BLOCKED）、交付物与证据路径、遗留风险、待决事项、下一步建议（如是否值得提交/发布）。
```

## 6. 操作员验收检查清单

全部提示词执行完后，逐项核对：

- [ ] `qiyun-standard/` 未被修改：`git -C qiyun-standard status --porcelain` 输出为空。
- [ ] `app/.qiyun/version-lock.yaml` 五项版本锁定齐全且与第 2 节一致。
- [ ] `app/.qiyun/init-record.md` 结论为 `PASS` / `CONDITIONAL PASS` / `FAIL` 之一；存在 `NOT_RUN` 时不是 `PASS`。
- [ ] `app/.qiyun/acceptance-test.md` 包含 AT-TRAE-01 ~ AT-TRAE-15 全部 15 项，每项有结果与证据（未执行标 `NOT_RUN` / `BLOCKED`）。
- [ ] `app/.qiyun/project-rules.md` 引用 CORE v1.1.0，保留 CORE 的 10 条强制约束，未放宽安全条款。
- [ ] `app/.qiyun/tasks/T-DEMO-001.yaml` 含 17 个必填字段；`history` 状态迁移合法（BACKLOG → ANALYSIS → PLANNING → APPROVAL_REQUIRED → READY → IN_PROGRESS → TESTING → REVIEW → ACCEPTANCE → DONE）；`approvals` 含 `APR-T-DEMO-001-1`。
- [ ] `app/docs/PRD-T-DEMO-001.md`、`design-T-DEMO-001.md`、`ADR-T-DEMO-001.md` 存在且无占位符。
- [ ] `app/todo.py`、`app/tests/test_todo.py` 存在；测试报告含真实命令、环境、退出码、结果、产物路径。
- [ ] 代码审查报告结论为 `APPROVE` 或问题已关闭；安全审查报告结论非 `FAIL`；交付报告结论与证据一致。
- [ ] 角色分离/降级说明已记录在任务单（Trae 多 Agent 能力为 `TO_VERIFY` 时，不得把单会话角色帽切换写成 `PASS`）。
- [ ] `app/` 下无 `.env`、密钥、证书；无第三方依赖安装痕迹。

## 7. 手动验收命令（在终端执行，独立复核）

```bash
cd ~/qiyun-trae-demo/app

# 1) 单元测试
python3 -m unittest discover -s tests -v
echo "exit=$?"

# 2) CLI 冒烟（使用临时数据文件，不污染默认数据）
export TODO_DATA=/tmp/qiyun-trae-demo-todos.json
rm -f "$TODO_DATA"
python3 todo.py add "买牛奶"; echo "exit=$?"
python3 todo.py add "写周报"; echo "exit=$?"
python3 todo.py list; echo "exit=$?"
python3 todo.py done 1; echo "exit=$?"
python3 todo.py list; echo "exit=$?"
python3 todo.py list --all; echo "exit=$?"
python3 todo.py remove 2; echo "exit=$?"
python3 todo.py done 999; echo "exit=$?"
python3 todo.py add "   "; echo "exit=$?"
python3 todo.py unknown; echo "exit=$?"
unset TODO_DATA
```

预期：单元测试退出码 0；`add`/`list`/`done`/`remove` 成功命令退出码 0；`done 999`、`add "   "`、`unknown` 退出码分别为 1、1、2，且 stderr 有明确错误信息、无 traceback。

## 8. 预期产物清单

```
app/
├── todo.py
├── tests/test_todo.py
├── README.md
├── CHANGELOG.md
├── docs/
│   ├── PRD-T-DEMO-001.md
│   ├── design-T-DEMO-001.md
│   └── ADR-T-DEMO-001.md
└── .qiyun/
    ├── version-lock.yaml
    ├── init-record.md
    ├── acceptance-test.md
    ├── project-rules.md
    ├── prompts/
    │   ├── cto.md
    │   └── management-roles.md
    ├── tasks/T-DEMO-001.yaml
    ├── approvals/APR-T-DEMO-001-1.json
    ├── handoffs/
    │   ├── T-DEMO-001-G1-G2.md
    │   └── T-DEMO-001-G2-G3.md
    ├── reports/
    │   ├── test-report-T-DEMO-001.md
    │   ├── code-review-T-DEMO-001.md
    │   ├── security-review-T-DEMO-001.md
    │   └── delivery-report-T-DEMO-001.md
    └── evidence/T-DEMO-001/
```

## 9. 说明与常见问题

| 问题 | 处理 |
| --- | --- |
| 提示词 01 中角色装配写不出真实配置 | 按 `capabilities.md` 降级，写入 `.qiyun/prompts/` 并在验收测试标 `NOT_RUN` / 降级，不要虚构 Trae 入口 |
| Trae 无法读取 `qiyun-standard/` | 确认打开的是 `QiYun-Trae-Demo` 根目录，而不是只打开 `app/` |
| 单元测试失败或 CLI 行为与规格不符 | 在失败阶段会话中要求修复并重新执行；不要跳过测试或把失败写成 PASS |
| 任务单状态跳跃 | 按 `protocols/task-state-machine.yaml` 逐级迁移并补 history |
| 不想走完 9 个会话 | 可只跑提示词 01（初始化验收）或 01→05（初始化 + 实现 + 自测），但验收结论必须如实标注未完成阶段 |
| 想测试 Trae 多 Agent 能力 | 若平台支持自定义 Agent，按 `platforms/trae/agent-config-guide.md` 为 CTO 与 4 个管理角色创建实例，再把各阶段提示词交给对应实例执行，并更新 `platform.yaml` 能力状态 |
