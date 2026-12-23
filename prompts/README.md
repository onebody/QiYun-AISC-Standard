# Prompts 提示词目录

> 文档编号：DOC-005 | 版本：1.0.0 | 层级：CORE

## 1. 结构

```
prompts/
├── master/         # CTO 总控提示词（唯一角色）
│   └── cto-master-prompt.md
├── departments/    # 常驻管理角色提示词 + 8 个部门负责人提示词
│   ├── pmo.md / chief-architect.md / qa-director.md / security-officer.md
│   └── product-lead.md / architecture-lead.md / design-lead.md / engineering-lead.md
│       / qa-lead.md / security-lead.md / devops-lead.md / delivery-lead.md
└── specialists/    # 专业 Agent 角色提示词（与 agents/registry.yaml 的 prompt_ref 对应）
    ├── product-manager.md / business-analyst.md
    ├── solution-architect.md / system-architect.md
    ├── ux-designer.md
    ├── backend-engineer.md / frontend-engineer.md / embedded-engineer.md / mobile-engineer.md
    ├── qa-engineer.md / automation-qa-engineer.md
    ├── security-engineer.md
    ├── devops-engineer.md / platform-engineer.md
    ├── release-manager.md / technical-writer.md
```

## 2. 提示词统一结构

所有提示词必须包含 10 个章节：角色身份、使命、权威依据、工作原则、输入、输出、流程、禁止事项、升级条件、自检清单（见 `standards/prompt-engineering-standard.md`）。

## 3. 平台适配层如何装配

平台适配不复制、不改写 CORE 提示词，而是"引用 + 追加"：

1. 读取 `prompts/<层级>/<role>.md` 作为主体。
2. 追加 `platforms/<platform>/cto-init-prompt.md`（仅 CTO）或 `platforms/<platform>/skills-and-experts.md` 中的平台说明章节（标注 `PLATFORM`）。
3. 在平台中创建 Agent 实例时，将实例 ID 与 `agent_id` 的对应关系记录到本地初始化记录。
4. 平台如对提示词有字数/格式限制，应裁剪平台无关的重复说明，但不得删减：安全条款、禁止事项、升级条件、证据要求；并将裁剪情况记录在平台验收测试结果中。

## 4. 新增提示词

1. 在 `agents/registry.yaml` 新增或确认角色条目。
2. 按统一结构新建提示词文件，头部写明 `prompt_id / version / role / agent_id / 层级`。
3. 运行 `python3 validation/validate.py`。
4. 在 `CHANGELOG.md` 记录（MINOR）。

## 5. 变量占位符

`{{platform}}`、`{{project_id}}`、`{{core_version}}` 等在运行时由平台初始化流程替换。不得在提示词中硬编码平台专属路径或平台名。
