# 自动校验项说明

> 文档编号：VAL-001 | 版本：1.1.0 | 层级：CORE

## 1. 运行方式

```bash
# 全量校验（13 组检查）
python3 validation/validate.py

# 查看通过项明细
python3 validation/validate.py -v

# 仅校验某个平台适配
python3 validation/validate.py --platform workbuddy
python3 validation/validate.py --platform trae
python3 validation/validate.py --platform qoder

# 刷新 MANIFEST.json（文件/哈希变化后执行）
python3 validation/generate_manifest.py
```

依赖：Python 3.8+、`pyyaml`、`jsonschema`（`python3 -m pip install pyyaml jsonschema`）。
退出码：`0` 全部通过；`1` 存在失败项；`2` 缺少依赖。

## 2. 检查分组

| 组 | 检查内容 | 失败典型原因 |
| --- | --- | --- |
| `directories` | 28 个必需目录存在（含 agents 9 类、prompts 3 类、platforms 3 平台） | 目录删除/改名 |
| `required_files` | 根文件、治理 8、标准 7、组织 4、协议 5、工作流 10、模板 11、Schema 7、示例 8、校验 4、文档 5、21 个 Agent 定义、29 个提示词、三平台各 12 文件 | 文件缺失 |
| `yaml` | 全部 `.yaml/.yml` 可解析且非空 | 缩进/语法错误 |
| `json` | 全部 `.json` 可解析 | 逗号/引号错误 |
| `schema` | `MANIFEST.json`、示例任务/审批/测试报告/结构化 Handoff、21 个 Agent 定义、示例 Agent、三个 `platform.yaml` 通过对应 JSON Schema（含日期格式） | 字段缺失、类型不符、枚举越界 |
| `agent_ids` | Agent ID 唯一、与文件名一致、`role==agent_id`；注册表与定义文件一一对应；`definition_ref`/`prompt_ref` 存在且一致；`capability_domains`/`category`/`type`/`status` 与注册表一致；能力域目录引用有效 | 重复 ID、注册表漏登记、引用路径错误 |
| `task_states` | 14 个状态在三处一致（`task.schema.json` / `task-state-machine.yaml` / `qatp.md`）；17 个必填字段与 Schema 一致且在协议中说明；迁移目标合法；终态无后继、非终态有后继；每个状态有进入/退出条件与有效责任人 | 状态漏改、字段漂移、迁移目标拼错 |
| `role_refs` | 管理角色/部门负责人提示词与定义存在；部门 `lead_role` 与 `agents_dir` 有效；示例任务与 `write_owners` 引用有效；`lifecycle-gates.yaml` 覆盖 G0-G5 且每阶段九要素齐全、owner/contributors/statuses 有效；29 个提示词含 10 个必备章节、头部含 `prompt_id`/`层级: CORE`、无禁用词 | 角色引用无效、提示词缺章节、出现越权用语 |
| `platforms` | 每平台 12 文件齐全；`platform.yaml` 字段与目录一致；`adapter_version` 语义化；`core_version_tested == VERSION`；VERSION 在 `core_version_required` 区间内；能力 ID 唯一且在 `capabilities.md` 有说明与验证方法；管理角色覆盖 5 个常驻角色、专业角色 >= 16；角色 core_ref/prompt_ref 存在；验收测试含 NOT_RUN 规则且用例 >= 12 | 平台文件缺失、版本不匹配、能力表与清单不一致 |
| `versions` | `VERSION` 语义化；`CHANGELOG` 含当前版本条目；`MANIFEST.version`、角色目录/注册表/状态机/门禁 `core_version`、三平台 `core_version_tested` 均等于 `VERSION`；QATP 协议版本与示例一致 | 升级时漏改某处版本 |
| `conflicts` | 关键规则存在性（权限非提示词替代、GR-01..GR-16、P0-P3、NOT_RUN、G0-G5、L1-L3、四个常驻管理角色）；CORE 目录不含 `.trae/`、`.qoder/`、`.workbuddy/` 平台专属路径；无 TODO/TBD/FIXME 占位；无过短空文件；三平台能力说明含 TO_VERIFY 语义与不得虚构声明；交接协议含结构化 Handoff 全部 11 个字段且模板含 JSON 结构 | 规则被误删、CORE 被平台内容污染、占位内容、结构化 Handoff 字段缺失 |
| `headers` | 各类 Markdown 头部含编号/版本/层级（或模板编号、prompt_id） | 新文档漏写头部 |
| `manifest` | `MANIFEST.json` 文件列表与仓库实际一致、`file_count` 正确、所有 `sha256` 匹配、层声明含 CORE/PLATFORM | 新增/修改文件后未刷新 MANIFEST |

## 3. 维护约定

1. 修改任意文件后：`python3 validation/generate_manifest.py && python3 validation/validate.py`。
2. 校验脚本本身变更属于 PATCH/MINOR，需在 `CHANGELOG.md` 记录。
3. 校验不通过不得发布新标签（`standards/versioning-standard.md` 第 6 节）。
