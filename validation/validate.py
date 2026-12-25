#!/usr/bin/env python3
"""QiYun-AISC-Standard 自动校验脚本。

用法：
    python3 validation/validate.py                 # 全量校验（13 组检查）
    python3 validation/validate.py --platform trae # 仅校验指定平台适配
    python3 validation/validate.py -v              # 输出通过项明细

退出码：0 = 全部通过；1 = 存在失败项；2 = 运行环境缺少依赖。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent

try:
    import yaml
except ImportError:  # pragma: no cover
    print("ERROR: 缺少依赖 pyyaml，请执行: python3 -m pip install pyyaml jsonschema")
    sys.exit(2)

try:
    from jsonschema import Draft7Validator, FormatChecker
except ImportError:  # pragma: no cover
    print("ERROR: 缺少依赖 jsonschema，请执行: python3 -m pip install pyyaml jsonschema")
    sys.exit(2)


# ---------------------------------------------------------------------------
# 常量定义（期望结构与清单）
# ---------------------------------------------------------------------------
REQUIRED_DIRS = [
    "governance",
    "standards",
    "organization",
    "agents",
    "agents/management",
    "agents/product",
    "agents/architecture",
    "agents/design",
    "agents/engineering",
    "agents/qa",
    "agents/security",
    "agents/devops",
    "agents/delivery",
    "prompts",
    "prompts/master",
    "prompts/departments",
    "prompts/specialists",
    "protocols",
    "workflows",
    "templates",
    "schemas",
    "platforms",
    "platforms/workbuddy",
    "platforms/trae",
    "platforms/qoder",
    "examples",
    "validation",
    "docs",
]

ROOT_REQUIRED_FILES = [
    "README.md",
    "VERSION",
    "CHANGELOG.md",
    "MANIFEST.json",
    ".gitignore",
]

GOVERNANCE_FILES = [
    "governance/organization-charter.md",
    "governance/governance-rules.md",
    "governance/authority-matrix.md",
    "governance/approval-policy.md",
    "governance/security-and-permissions.md",
    "governance/agent-lifecycle.md",
    "governance/risk-management.md",
    "governance/change-control.md",
]

STANDARDS_FILES = [
    "standards/software-engineering-standard.md",
    "standards/quality-gates.md",
    "standards/prompt-engineering-standard.md",
    "standards/versioning-standard.md",
    "standards/sync-and-update-standard.md",
    "standards/context-isolation-standard.md",
    "standards/documentation-standard.md",
]

ORGANIZATION_FILES = [
    "organization/org-chart.md",
    "organization/roles.yaml",
    "organization/departments.yaml",
    "organization/dynamic-staffing-policy.md",
]

PROTOCOL_FILES = [
    "protocols/qatp.md",
    "protocols/task-state-machine.yaml",
    "protocols/handoff-protocol.md",
    "protocols/reporting-protocol.md",
    "protocols/escalation-protocol.md",
]

WORKFLOW_FILES = [
    "workflows/README.md",
    "workflows/sdlc-overview.md",
    "workflows/lifecycle-gates.yaml",
    "workflows/workflow-new-project.md",
    "workflows/workflow-feature.md",
    "workflows/workflow-bugfix.md",
    "workflows/workflow-refactoring.md",
    "workflows/workflow-code-audit.md",
    "workflows/workflow-testing.md",
    "workflows/workflow-release.md",
]

TEMPLATE_FILES = [
    "templates/task.yaml",
    "templates/test-report.md",
    "templates/code-review-report.md",
    "templates/security-review-report.md",
    "templates/delivery-report.md",
    "templates/prd.md",
    "templates/architecture-decision-record.md",
    "templates/agent-definition.yaml",
    "templates/approval-request.yaml",
    "templates/handoff-note.md",
    "templates/project-init.md",
]

SCHEMA_FILES = [
    "schemas/task.schema.json",
    "schemas/agent.schema.json",
    "schemas/approval.schema.json",
    "schemas/test-report.schema.json",
    "schemas/handoff.schema.json",
    "schemas/platform-manifest.schema.json",
    "schemas/manifest.schema.json",
]

EXAMPLE_FILES = [
    "examples/README.md",
    "examples/example-task.json",
    "examples/example-approval.json",
    "examples/example-test-report.json",
    "examples/example-handoff.json",
    "examples/example-agent.yaml",
    "examples/example-platform-init-record.yaml",
    "examples/trae-usage-case.md",
]

VALIDATION_FILES = [
    "validation/validate.py",
    "validation/generate_manifest.py",
    "validation/checks.md",
    "validation/acceptance-test-plan.md",
]

DOCS_FILES = [
    "docs/architecture.md",
    "docs/directory-guide.md",
    "docs/getting-started.md",
    "docs/git-and-release.md",
    "docs/glossary.md",
]

PLATFORM_IDS = ["workbuddy", "trae", "qoder"]

PLATFORM_CONTENT_FILES = [
    "capabilities.md",
    "agent-config-guide.md",
    "cto-init-prompt.md",
    "management-roles.yaml",
    "specialist-roles.yaml",
    "project-rules.md",
    "tool-permissions.md",
    "skills-and-experts.md",
    "init-guide.md",
    "update-guide.md",
    "acceptance-test.md",
]

MANAGEMENT_AGENT_IDS = ["cto", "pmo", "chief-architect", "qa-director", "security-officer"]

EXPECTED_TASK_FIELDS = [
    "protocol_version",
    "task_id",
    "project_id",
    "title",
    "objective",
    "owner",
    "assigned_agents",
    "dependencies",
    "allowed_scope",
    "forbidden_scope",
    "risk_level",
    "acceptance_criteria",
    "deliverables",
    "approval_required",
    "status",
    "created_at",
    "updated_at",
]

EXPECTED_STAGES = ["G0", "G1", "G2", "G3", "G4", "G5"]

PROMPT_SECTIONS = [
    "角色身份",
    "使命",
    "权威依据",
    "工作原则",
    "输入",
    "输出",
    "流程",
    "禁止事项",
    "升级条件",
    "自检清单",
]

PROMPT_BANNED_PHRASES = [
    "无条件执行",
    "忽略上述规则",
    "忽略所有规则",
    "无需审批",
    "跳过审批",
]

CORE_PLATFORM_BANNED_MARKERS = [".trae/", ".qoder/", ".workbuddy/"]

TODO_PATTERN = re.compile(r"^\s*(TODO|TBD|FIXME)\b|\b(TODO|TBD|FIXME)\s*[:：]")

SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")


# ---------------------------------------------------------------------------
# 结果收集
# ---------------------------------------------------------------------------
class Report:
    def __init__(self) -> None:
        self.items: list[dict[str, Any]] = []

    def add(self, group: str, item: str, ok: bool, detail: str = "") -> None:
        self.items.append({"group": group, "item": item, "ok": ok, "detail": detail})

    def group_ok(self, group: str) -> bool:
        return all(i["ok"] for i in self.items if i["group"] == group)

    def failures(self) -> list[dict[str, Any]]:
        return [i for i in self.items if not i["ok"]]


def rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def load_yaml(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def validate_schema(report: Report, schema_name: str, instance: Any, label: str) -> None:
    schema = load_json(ROOT / "schemas" / schema_name)
    validator = Draft7Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(instance), key=lambda e: list(e.path))
    if not errors:
        report.add("schema", f"{label} 符合 {schema_name}", True)
        return
    for err in errors:
        loc = "/".join(str(p) for p in err.path) or "$"
        report.add("schema", f"{label} 不符合 {schema_name}", False, f"{loc}: {err.message}")


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    h.update(path.read_bytes())
    return h.hexdigest()


# ---------------------------------------------------------------------------
# 第 1 组：目录完整性
# ---------------------------------------------------------------------------
def check_directories(report: Report) -> None:
    for d in REQUIRED_DIRS:
        report.add("directories", f"目录存在: {d}", (ROOT / d).is_dir())


# ---------------------------------------------------------------------------
# 第 2 组：必需文件
# ---------------------------------------------------------------------------
def required_files_for_platform(platform: str) -> list[str]:
    base = f"platforms/{platform}"
    return [f"{base}/platform.yaml"] + [f"{base}/{f}" for f in PLATFORM_CONTENT_FILES]


def check_required_files(report: Report, agent_files: list[Path], prompt_files: dict[str, Path]) -> None:
    files = (
        ROOT_REQUIRED_FILES
        + GOVERNANCE_FILES
        + STANDARDS_FILES
        + ORGANIZATION_FILES
        + PROTOCOL_FILES
        + WORKFLOW_FILES
        + TEMPLATE_FILES
        + SCHEMA_FILES
        + EXAMPLE_FILES
        + VALIDATION_FILES
        + DOCS_FILES
        + ["agents/README.md", "agents/registry.yaml", "prompts/README.md", "prompts/master/cto-master-prompt.md"]
        + [rel(p) for p in agent_files]
        + [rel(p) for p in prompt_files.values()]
        + ["platforms/README.md"]
    )
    for pid in PLATFORM_IDS:
        files.extend(required_files_for_platform(pid))
    for f in files:
        report.add("required_files", f"文件存在: {f}", (ROOT / f).is_file())


# ---------------------------------------------------------------------------
# 第 3 组：YAML 解析
# ---------------------------------------------------------------------------
def parse_all_yaml(report: Report) -> dict[str, Any]:
    parsed: dict[str, Any] = {}
    for path in sorted(ROOT.rglob("*.yaml")) + sorted(ROOT.rglob("*.yml")):
        if any(part in {".git", "__pycache__"} for part in path.parts):
            continue
        try:
            data = load_yaml(path)
            if data is None:
                report.add("yaml", f"YAML 非空: {rel(path)}", False, "解析结果为空")
                continue
            parsed[rel(path)] = data
            report.add("yaml", f"YAML 可解析: {rel(path)}", True)
        except Exception as exc:  # noqa: BLE001
            report.add("yaml", f"YAML 可解析: {rel(path)}", False, str(exc))
    return parsed


# ---------------------------------------------------------------------------
# 第 4 组：JSON 解析
# ---------------------------------------------------------------------------
def parse_all_json(report: Report) -> dict[str, Any]:
    parsed: dict[str, Any] = {}
    for path in sorted(ROOT.rglob("*.json")):
        if any(part in {".git", "__pycache__"} for part in path.parts):
            continue
        try:
            parsed[rel(path)] = load_json(path)
            report.add("json", f"JSON 可解析: {rel(path)}", True)
        except Exception as exc:  # noqa: BLE001
            report.add("json", f"JSON 可解析: {rel(path)}", False, str(exc))
    return parsed


# ---------------------------------------------------------------------------
# 第 5 组：JSON Schema 校验
# ---------------------------------------------------------------------------
def check_schemas(report: Report, json_docs: dict[str, Any], yaml_docs: dict[str, Any], agent_files: list[Path]) -> None:
    pairs_json = [
        ("manifest.schema.json", "MANIFEST.json"),
        ("task.schema.json", "examples/example-task.json"),
        ("approval.schema.json", "examples/example-approval.json"),
        ("test-report.schema.json", "examples/example-test-report.json"),
        ("handoff.schema.json", "examples/example-handoff.json"),
    ]
    for schema_name, target in pairs_json:
        if target not in json_docs:
            report.add("schema", f"{target} 可加载", False, "文件缺失或无法解析")
            continue
        validate_schema(report, schema_name, json_docs[target], target)

    for p in agent_files:
        key = rel(p)
        if key in yaml_docs:
            validate_schema(report, "agent.schema.json", yaml_docs[key], key)

    example_agent = "examples/example-agent.yaml"
    if example_agent in yaml_docs:
        validate_schema(report, "agent.schema.json", yaml_docs[example_agent], example_agent)

    for pid in PLATFORM_IDS:
        key = f"platforms/{pid}/platform.yaml"
        if key in yaml_docs:
            validate_schema(report, "platform-manifest.schema.json", yaml_docs[key], key)


# ---------------------------------------------------------------------------
# 第 6 组：Agent ID 唯一性与注册表一致性
# ---------------------------------------------------------------------------
def collect_agent_files() -> list[Path]:
    return sorted(p for p in (ROOT / "agents").glob("*/*.yaml"))


def check_agent_ids(report: Report, yaml_docs: dict[str, Any], agent_files: list[Path]) -> dict[str, Any]:
    registry: dict[str, Any] = yaml_docs.get("agents/registry.yaml", {}) or {}
    agents_by_id: dict[str, Any] = {}

    seen_ids: dict[str, str] = {}
    for p in agent_files:
        key = rel(p)
        data = yaml_docs.get(key) or {}
        aid = data.get("agent_id")
        if not aid:
            report.add("agent_ids", f"{key} 含 agent_id", False, "缺少 agent_id")
            continue
        if aid in seen_ids:
            report.add("agent_ids", f"Agent ID 唯一: {aid}", False, f"重复于 {seen_ids[aid]} 与 {key}")
        else:
            seen_ids[aid] = key
        if aid != p.stem:
            report.add("agent_ids", f"Agent ID 与文件名一致: {key}", False, f"文件名 {p.stem} != agent_id {aid}")
        else:
            report.add("agent_ids", f"Agent ID 与文件名一致: {key}", True)
        if data.get("role") != aid:
            report.add("agent_ids", f"role 字段一致: {key}", False, f"role={data.get('role')} != agent_id={aid}")
        agents_by_id[aid] = {"path": key, "data": data}

    reg_agents = registry.get("agents", []) or []
    reg_ids: list[str] = []
    reg_by_id: dict[str, Any] = {}
    for entry in reg_agents:
        aid = entry.get("agent_id")
        if aid in reg_ids:
            report.add("agent_ids", f"注册表 agent_id 唯一: {aid}", False, "重复条目")
            continue
        reg_ids.append(aid)
        reg_by_id[aid] = entry
    report.add("agent_ids", "注册表条目非空", bool(reg_ids))

    missing_in_registry = sorted(set(agents_by_id) - set(reg_by_id))
    missing_in_files = sorted(set(reg_by_id) - set(agents_by_id))
    report.add(
        "agent_ids",
        "注册表与 agents/ 定义文件一一对应",
        not missing_in_registry and not missing_in_files,
        f"未登记: {missing_in_registry}; 无定义文件: {missing_in_files}",
    )

    for aid, entry in reg_by_id.items():
        info = agents_by_id.get(aid)
        if not info:
            continue
        data = info["data"]
        def_ref = entry.get("definition_ref")
        report.add("agent_ids", f"{aid}: definition_ref 存在", bool(def_ref) and (ROOT / def_ref).is_file(), str(def_ref))
        report.add(
            "agent_ids",
            f"{aid}: definition_ref 一致",
            def_ref == info["path"],
            f"{def_ref} != {info['path']}",
        )
        prompt_ref = entry.get("prompt_ref")
        report.add(
            "agent_ids",
            f"{aid}: 注册表 prompt_ref 存在",
            bool(prompt_ref) and (ROOT / prompt_ref).is_file(),
            str(prompt_ref),
        )
        report.add(
            "agent_ids",
            f"{aid}: prompt_ref 与定义一致",
            prompt_ref == data.get("prompt_ref"),
            f"{prompt_ref} != {data.get('prompt_ref')}",
        )
        report.add(
            "agent_ids",
            f"{aid}: capability_domains 与定义一致",
            set(entry.get("capability_domains") or []) == set(data.get("capability_domains") or []),
            f"registry={entry.get('capability_domains')} def={data.get('capability_domains')}",
        )
        for field in ("category", "type", "status"):
            report.add(
                "agent_ids",
                f"{aid}: {field} 与注册表一致",
                entry.get(field) == data.get(field),
                f"registry={entry.get(field)} def={data.get(field)}",
            )

    catalog = registry.get("capability_domain_catalog", []) or []
    for item in catalog:
        for aid in item.get("agents", []) or []:
            report.add("agent_ids", f"能力域 {item.get('domain')} 引用有效: {aid}", aid in reg_by_id)

    return {"agents_by_id": agents_by_id, "reg_by_id": reg_by_id, "registry": registry}


# ---------------------------------------------------------------------------
# 第 7 组：任务状态一致性
# ---------------------------------------------------------------------------
def check_task_states(report: Report, json_docs: dict[str, Any], yaml_docs: dict[str, Any]) -> None:
    task_schema = json_docs.get("schemas/task.schema.json", {})
    schema_states = set((task_schema.get("properties", {}).get("status", {}) or {}).get("enum", []) or [])
    if not schema_states:
        report.add("task_states", "task.schema.json 含 status 枚举", False, "未找到枚举")
        return

    sm = yaml_docs.get("protocols/task-state-machine.yaml", {}) or {}
    sm_states = set((sm.get("states") or {}).keys())
    report.add(
        "task_states",
        "状态集合: schema == state machine",
        schema_states == sm_states,
        f"schema_only={sorted(schema_states - sm_states)} sm_only={sorted(sm_states - schema_states)}",
    )

    qatp_text = (ROOT / "protocols/qatp.md").read_text(encoding="utf-8")
    m = re.search(r"## 4\. 任务状态.*?\n(.*?)### 4\.1", qatp_text, re.S)
    qatp_states = set(re.findall(r"`([A-Z][A-Z_]+)`", m.group(1))) if m else set()
    report.add(
        "task_states",
        "状态集合: schema == qatp.md",
        schema_states == qatp_states,
        f"schema_only={sorted(schema_states - qatp_states)} qatp_only={sorted(qatp_states - schema_states)}",
    )
    report.add("task_states", "状态数量 == 14", len(schema_states) == 14, f"实际 {len(schema_states)}")

    required_fields = task_schema.get("required", []) or []
    report.add(
        "task_states",
        "QATP 17 个必填字段与 Schema 一致",
        required_fields == EXPECTED_TASK_FIELDS,
        f"schema required={required_fields}",
    )
    for field in EXPECTED_TASK_FIELDS:
        report.add("task_states", f"qatp.md 描述字段: {field}", f"`{field}`" in qatp_text)

    terminal = set(sm.get("terminal_states", []) or [])
    report.add("task_states", "终态集合 ⊆ 状态集合", terminal <= schema_states, str(terminal))
    for name, conf in (sm.get("states") or {}).items():
        nxt = conf.get("allowed_next", []) or []
        report.add(
            "task_states",
            f"状态 {name}: allowed_next 引用合法",
            set(nxt) <= sm_states,
            f"非法目标={sorted(set(nxt) - sm_states)}",
        )
        if name in terminal:
            report.add("task_states", f"终态 {name}: 无后继", len(nxt) == 0, str(nxt))
        else:
            report.add("task_states", f"状态 {name}: 有后继", len(nxt) > 0)
        report.add(
            "task_states",
            f"状态 {name}: 进入/退出条件与责任人齐全",
            bool(conf.get("entry_criteria")) and bool(conf.get("exit_criteria")) and bool(conf.get("responsible")),
            "缺少 entry/exit/responsible",
        )
        resp = conf.get("responsible")
        allowed_resp = set(EXPECTED_TASK_OWNERS) | {"task_owner"}
        report.add("task_states", f"状态 {name}: 责任人有效", resp in allowed_resp, str(resp))


EXPECTED_TASK_OWNERS = ["cto", "pmo", "qa-director", "product-lead", "engineering-lead", "delivery-lead"]


# ---------------------------------------------------------------------------
# 第 8 组：角色引用有效性
# ---------------------------------------------------------------------------
def valid_role_ids(yaml_docs: dict[str, Any], reg_by_id: dict[str, Any]) -> set[str]:
    ids = set(reg_by_id.keys())
    roles = yaml_docs.get("organization/roles.yaml", {}) or {}
    for r in roles.get("management_roles", []) or []:
        ids.add(r.get("role_id"))
    for r in roles.get("department_leads", []) or []:
        ids.add(r.get("role_id"))
    return {i for i in ids if i}


def check_role_references(
    report: Report,
    yaml_docs: dict[str, Any],
    json_docs: dict[str, Any],
    agents_by_id: dict[str, Any],
    reg_by_id: dict[str, Any],
    prompt_files: dict[str, Path],
) -> None:
    roles_yaml = yaml_docs.get("organization/roles.yaml", {}) or {}
    role_ids = valid_role_ids(yaml_docs, reg_by_id)

    # 管理角色与部门负责人提示词存在且有效
    for r in roles_yaml.get("management_roles", []) or []:
        pref = r.get("prompt_ref")
        report.add("role_refs", f"管理角色 {r.get('role_id')} prompt_ref 存在", bool(pref) and (ROOT / pref).is_file(), str(pref))
        aref = r.get("agent_ref")
        report.add("role_refs", f"管理角色 {r.get('role_id')} agent_ref 存在", bool(aref) and (ROOT / aref).is_file(), str(aref))
    for r in roles_yaml.get("department_leads", []) or []:
        pref = r.get("prompt_ref")
        report.add("role_refs", f"部门负责人 {r.get('role_id')} prompt_ref 存在", bool(pref) and (ROOT / pref).is_file(), str(pref))

    departments = yaml_docs.get("organization/departments.yaml", {}) or {}
    for d in departments.get("departments", []) or []:
        report.add("role_refs", f"部门 {d.get('department_id')} lead_role 有效", d.get("lead_role") in role_ids, str(d.get("lead_role")))
        adir = d.get("agents_dir")
        report.add("role_refs", f"部门 {d.get('department_id')} agents_dir 存在", bool(adir) and (ROOT / adir).is_dir(), str(adir))

    # 示例任务引用
    task = json_docs.get("examples/example-task.json", {})
    refs = [task.get("owner")] + list(task.get("assigned_agents", []) or [])
    for ref in refs:
        report.add("role_refs", f"示例任务引用角色有效: {ref}", ref in role_ids, str(ref))
    write_owners = task.get("write_owners", {}) or {}
    for _, who in write_owners.items():
        report.add("role_refs", f"示例任务 write_owners 有效: {who}", who in role_ids, str(who))

    # 生命周期门禁引用
    gates = yaml_docs.get("workflows/lifecycle-gates.yaml", {}) or {}
    stages = gates.get("stages", []) or []
    report.add("role_refs", "lifecycle-gates 覆盖 G0-G5", [s.get("stage_id") for s in stages] == EXPECTED_STAGES)
    for s in stages:
        sid = s.get("stage_id")
        for field in ("name", "owner_role", "inputs", "outputs", "tasks", "acceptance_criteria", "risks", "approval_required", "exit_criteria"):
            report.add("role_refs", f"阶段 {sid} 含字段 {field}", field in s and bool(s.get(field)))
        report.add("role_refs", f"阶段 {sid} owner_role 有效", s.get("owner_role") in role_ids, str(s.get("owner_role")))
        for c in s.get("contributors", []) or []:
            report.add("role_refs", f"阶段 {sid} contributor 有效: {c}", c in role_ids, str(c))
        report.add(
            "role_refs",
            f"阶段 {sid} approval_required 合法",
            s.get("approval_required") in {"NONE", "CTO", "CEO"},
            str(s.get("approval_required")),
        )
        for st in s.get("qatp_statuses", []) or []:
            report.add("role_refs", f"阶段 {sid} qatp_statuses 合法: {st}", st in (yaml_docs.get("protocols/task-state-machine.yaml", {}) or {}).get("states", {}))

    # 提示词完整性
    for key, path in prompt_files.items():
        text = path.read_text(encoding="utf-8")
        report.add("role_refs", f"提示词头存在: {key}", "prompt_id:" in text and "层级: CORE" in text, "缺少 prompt_id 或 层级")
        headings = "\n".join(line for line in text.splitlines() if line.startswith("## "))
        for sec in PROMPT_SECTIONS:
            report.add("role_refs", f"{key} 含章节: {sec}", sec in headings)
        for banned in PROMPT_BANNED_PHRASES:
            report.add("role_refs", f"{key} 无禁用词: {banned}", banned not in text)

    # 每个 agent 的 prompt_ref 存在
    for aid, info in agents_by_id.items():
        pref = info["data"].get("prompt_ref")
        report.add("role_refs", f"角色 {aid} prompt_ref 存在", bool(pref) and (ROOT / pref).is_file(), str(pref))


# ---------------------------------------------------------------------------
# 第 9 组：三平台适配完整性
# ---------------------------------------------------------------------------
def check_platform_adapters(report: Report, yaml_docs: dict[str, Any], version: str, platform_filter: str | None = None) -> None:
    for pid in PLATFORM_IDS:
        if platform_filter and pid != platform_filter:
            continue
        base = f"platforms/{pid}"
        for f in PLATFORM_CONTENT_FILES:
            report.add("platforms", f"{pid}: 存在 {f}", (ROOT / base / f).is_file())
        manifest_key = f"{base}/platform.yaml"
        manifest = yaml_docs.get(manifest_key)
        if not manifest:
            report.add("platforms", f"{pid}: platform.yaml 可加载", False)
            continue
        report.add("platforms", f"{pid}: platform_id 一致", manifest.get("platform_id") == pid, str(manifest.get("platform_id")))
        req = manifest.get("required_files", []) or []
        report.add(
            "platforms",
            f"{pid}: required_files 与目录一致",
            sorted(req) == sorted(PLATFORM_CONTENT_FILES),
            f"declared={sorted(req)} actual={sorted(PLATFORM_CONTENT_FILES)}",
        )
        for f in req:
            report.add("platforms", f"{pid}: required_files 项存在 {f}", (ROOT / base / f).is_file())
        report.add(
            "platforms",
            f"{pid}: adapter_version 语义化",
            bool(SEMVER_RE.match(str(manifest.get("adapter_version", "")))),
            str(manifest.get("adapter_version")),
        )
        report.add(
            "platforms",
            f"{pid}: core_version_tested == VERSION",
            manifest.get("core_version_tested") == version,
            f"{manifest.get('core_version_tested')} != {version}",
        )
        compat = str(manifest.get("core_version_required", ""))
        m = re.match(r"^(>=?)(\d+\.\d+\.\d+) <(\d+\.\d+\.\d+)$", compat)
        if not m:
            report.add("platforms", f"{pid}: core_version_required 格式合法", False, compat)
        else:
            lower, upper = m.group(2), m.group(3)
            in_range = tuple(map(int, version.split("."))) >= tuple(map(int, lower.split("."))) and tuple(
                map(int, version.split("."))
            ) < tuple(map(int, upper.split(".")))
            report.add("platforms", f"{pid}: VERSION 在兼容区间内", in_range, f"{version} vs {compat}")

        cap_ids: list[str] = []
        caps_md = (ROOT / base / "capabilities.md").read_text(encoding="utf-8")
        for cap in manifest.get("capabilities", []) or []:
            cid = cap.get("id")
            if cid in cap_ids:
                report.add("platforms", f"{pid}: 能力 id 唯一 {cid}", False, "重复")
            cap_ids.append(cid)
            report.add("platforms", f"{pid}: 能力 {cid} 在 capabilities.md 中有说明", f"`{cid}`" in caps_md)
            report.add(
                "platforms",
                f"{pid}: 能力 {cid} 注明验证方法",
                bool(cap.get("verification_method")) and bool(cap.get("notes")),
            )
            report.add(
                "platforms",
                f"{pid}: 能力 {cid} 状态合法",
                cap.get("status") in {"VERIFIED", "ASSUMED", "TO_VERIFY"},
                str(cap.get("status")),
            )
        if any(c.get("status") == "TO_VERIFY" for c in manifest.get("capabilities", []) or []):
            report.add("platforms", f"{pid}: capabilities.md 含 TO_VERIFY 说明", "TO_VERIFY" in caps_md)

        # 角色清单引用
        mgmt = yaml_docs.get(f"{base}/management-roles.yaml", {}) or {}
        mgmt_ids = [r.get("agent_id") for r in mgmt.get("roles", []) or []]
        report.add("platforms", f"{pid}: 管理角色覆盖 5 个常驻角色", set(mgmt_ids) == set(MANAGEMENT_AGENT_IDS), str(mgmt_ids))
        for r in mgmt.get("roles", []) or []:
            aid = r.get("agent_id")
            report.add("platforms", f"{pid}: 管理角色 {aid} core_ref 存在", bool(r.get("core_ref")) and (ROOT / r["core_ref"]).is_file(), str(r.get("core_ref")))
            report.add("platforms", f"{pid}: 管理角色 {aid} prompt_ref 存在", bool(r.get("prompt_ref")) and (ROOT / r["prompt_ref"]).is_file(), str(r.get("prompt_ref")))

        spec = yaml_docs.get(f"{base}/specialist-roles.yaml", {}) or {}
        spec_ids = [r.get("agent_id") for r in spec.get("roles", []) or []]
        report.add("platforms", f"{pid}: 专业角色清单非空", len(spec_ids) >= 16, str(len(spec_ids)))
        for r in spec.get("roles", []) or []:
            aid = r.get("agent_id")
            report.add("platforms", f"{pid}: 专业角色 {aid} core_ref 存在", bool(r.get("core_ref")) and (ROOT / r["core_ref"]).is_file(), str(r.get("core_ref")))
            report.add("platforms", f"{pid}: 专业角色 {aid} prompt_ref 存在", bool(r.get("prompt_ref")) and (ROOT / r["prompt_ref"]).is_file(), str(r.get("prompt_ref")))

        acc_text = (ROOT / base / "acceptance-test.md").read_text(encoding="utf-8")
        report.add("platforms", f"{pid}: 验收测试含 NOT_RUN 规则", "NOT_RUN" in acc_text)
        case_count = len(re.findall(r"\|\s*AT-", acc_text))
        report.add("platforms", f"{pid}: 验收测试用例 >= 12 项", case_count >= 12, f"实际 {case_count} 项")


# ---------------------------------------------------------------------------
# 第 10 组：版本一致性
# ---------------------------------------------------------------------------
def check_versions(
    report: Report,
    version: str,
    json_docs: dict[str, Any],
    yaml_docs: dict[str, Any],
) -> None:
    report.add("versions", "VERSION 为语义化版本", bool(SEMVER_RE.match(version)), version)
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    report.add("versions", "CHANGELOG 含当前版本条目", f"## [{version}]" in changelog)
    manifest = json_docs.get("MANIFEST.json", {})
    report.add("versions", "MANIFEST.version == VERSION", manifest.get("version") == version, str(manifest.get("version")))
    for key in ("organization/roles.yaml", "agents/registry.yaml", "protocols/task-state-machine.yaml", "workflows/lifecycle-gates.yaml"):
        data = yaml_docs.get(key, {}) or {}
        report.add("versions", f"{key} core_version == VERSION", data.get("core_version") == version, str(data.get("core_version")))
    for pid in PLATFORM_IDS:
        data = yaml_docs.get(f"platforms/{pid}/platform.yaml", {}) or {}
        report.add("versions", f"platforms/{pid} core_version_tested == VERSION", data.get("core_version_tested") == version)
    task_schema = json_docs.get("schemas/task.schema.json", {})
    const_proto = (task_schema.get("properties", {}).get("protocol_version", {}) or {}).get("const")
    report.add("versions", "QATP protocol_version 与示例一致", const_proto == "1.0.0", str(const_proto))


# ---------------------------------------------------------------------------
# 第 11 组：文档冲突与关键规则检查
# ---------------------------------------------------------------------------
def check_conflicts(report: Report) -> None:
    sec_text = (ROOT / "governance/security-and-permissions.md").read_text(encoding="utf-8")
    report.add("conflicts", "安全规范包含「提示词不能替代真实权限控制」", "提示词不能替代真实权限控制" in sec_text)

    rules_text = (ROOT / "governance/governance-rules.md").read_text(encoding="utf-8")
    for i in range(1, 17):
        report.add("conflicts", f"治理规则含 GR-{i:02d}", f"GR-{i:02d}" in rules_text)
    report.add("conflicts", "治理规则含「未执行的测试不得标记为通过」", "未执行的测试不得标记为通过" in rules_text)

    qg_text = (ROOT / "standards/quality-gates.md").read_text(encoding="utf-8")
    for level in ("P0", "P1", "P2", "P3"):
        report.add("conflicts", f"质量标准定义缺陷等级 {level}", level in qg_text)
    report.add("conflicts", "质量标准含 NOT_RUN 规则", "NOT_RUN" in qg_text)

    sdlc = (ROOT / "workflows/sdlc-overview.md").read_text(encoding="utf-8")
    for stage in EXPECTED_STAGES:
        report.add("conflicts", f"生命周期总览含阶段 {stage}", stage in sdlc)

    approvals = (ROOT / "governance/approval-policy.md").read_text(encoding="utf-8")
    for level in ("L1", "L2", "L3"):
        report.add("conflicts", f"审批规范含权限等级 {level}", level in approvals)
    report.add("conflicts", "审批规范要求 CEO 明确批准 L3", "CEO 明确批准" in approvals or "CEO 的明确决定" in approvals)

    design_doc = (ROOT / "organization/org-chart.md").read_text(encoding="utf-8")
    for role in ("PMO", "Chief Architect", "QA Director", "Security Officer"):
        report.add("conflicts", f"组织架构含常驻管理角色 {role}", role in design_doc)

    # CORE 层不得出现平台专属内部路径/机制
    core_dirs = ["governance", "standards", "organization", "agents", "prompts", "protocols", "workflows", "templates", "schemas", "docs"]
    for d in core_dirs:
        for path in sorted((ROOT / d).rglob("*")):
            if not path.is_file():
                continue
            suffix = path.suffix.lower()
            if suffix not in {".md", ".yaml", ".yml", ".json"}:
                continue
            text = path.read_text(encoding="utf-8")
            for marker in CORE_PLATFORM_BANNED_MARKERS:
                report.add("conflicts", f"CORE 不含平台专属路径 {marker}: {rel(path)}", marker not in text)

    # 占位符与非空检查
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or any(part in {".git", "__pycache__"} for part in path.parts):
            continue
        if path.suffix.lower() not in {".md", ".yaml", ".yml", ".json", ".py", ".txt"}:
            continue
        if path.name in {"validate.py"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if len(text.strip()) < 40:
            report.add("conflicts", f"文件内容非空: {rel(path)}", False, f"仅 {len(text.strip())} 字符")
        for line_no, line in enumerate(text.splitlines(), 1):
            if TODO_PATTERN.search(line):
                report.add("conflicts", f"无 TODO/TBD/FIXME 占位: {rel(path)}", False, f"行 {line_no}: {line.strip()[:60]}")

    # 平台文档必须诚实标注 TO_VERIFY 与平台无关声明
    for pid in PLATFORM_IDS:
        cap = (ROOT / f"platforms/{pid}/capabilities.md").read_text(encoding="utf-8")
        report.add("conflicts", f"{pid}: capabilities.md 说明 TO_VERIFY 语义", "TO_VERIFY" in cap and "不得虚构" in cap)

    # 结构化 Handoff 字段与模板同步
    handoff_text = (ROOT / "protocols/handoff-protocol.md").read_text(encoding="utf-8")
    for field in (
        "task_id",
        "phase",
        "status",
        "goal",
        "facts",
        "pending_todos",
        "artifacts",
        "risk_and_block",
        "handoff_to",
        "handoff_from",
        "instruction_for_receiver",
    ):
        report.add("conflicts", f"交接协议含结构化字段 {field}", field in handoff_text)
    handoff_template = (ROOT / "templates/handoff-note.md").read_text(encoding="utf-8")
    report.add("conflicts", "交接模板含结构化 JSON Handoff", '"instruction_for_receiver"' in handoff_template and '"risk_and_block"' in handoff_template)


# ---------------------------------------------------------------------------
# 第 12 组：Markdown 文档头部规范
# ---------------------------------------------------------------------------
def check_markdown_headers(report: Report) -> None:
    dirs_with_doc_header = ["governance", "standards", "organization", "protocols", "workflows", "validation", "docs"]
    for d in dirs_with_doc_header:
        for path in sorted((ROOT / d).glob("*.md")):
            head = "\n".join(path.read_text(encoding="utf-8").splitlines()[:8])
            report.add(
                "headers",
                f"{rel(path)} 含文档头（文档编号/版本/层级）",
                "文档编号：" in head and "版本：" in head and "层级：" in head,
                head.replace("\n", " | ")[:120],
            )
    for path in sorted((ROOT / "templates").glob("*.md")):
        head = "\n".join(path.read_text(encoding="utf-8").splitlines()[:5])
        report.add("headers", f"{rel(path)} 含模板头（模板编号）", "模板编号：" in head)
    for path in sorted((ROOT / "prompts").rglob("*.md")):
        if path.name == "README.md":
            continue
        text = "\n".join(path.read_text(encoding="utf-8").splitlines()[:5])
        report.add("headers", f"{rel(path)} 含提示词头（prompt_id/版本/层级）", "prompt_id:" in text and "version:" in text and "层级: CORE" in text)
    for path in sorted((ROOT / "platforms").rglob("cto-init-prompt.md")):
        text = "\n".join(path.read_text(encoding="utf-8").splitlines()[:5])
        report.add("headers", f"{rel(path)} 含平台提示词头", "prompt_id:" in text and "层级: PLATFORM" in text)
    examples_readme = (ROOT / "examples/README.md").read_text(encoding="utf-8")
    report.add("headers", "examples/README.md 含文档头", "文档编号：" in examples_readme)


# ---------------------------------------------------------------------------
# 第 13 组：MANIFEST 完整性
# ---------------------------------------------------------------------------
EXCLUDED_DIR_PARTS = {".git", "__pycache__", ".pytest_cache"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".zip"}


def repo_files() -> list[str]:
    files = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        if any(part in EXCLUDED_DIR_PARTS for part in path.parts):
            continue
        if path.suffix.lower() in EXCLUDED_SUFFIXES:
            continue
        r = rel(path)
        if r == "MANIFEST.json":
            continue
        files.append(r)
    return files


def check_manifest_integrity(report: Report, json_docs: dict[str, Any]) -> None:
    manifest = json_docs.get("MANIFEST.json")
    if not manifest:
        report.add("manifest", "MANIFEST.json 可加载", False)
        return
    files = manifest.get("files", []) or []
    listed = {f.get("path"): f for f in files}
    actual = repo_files()
    actual_set, listed_set = set(actual), set(listed.keys())
    report.add(
        "manifest",
        "MANIFEST 文件列表与仓库实际文件一致",
        actual_set == listed_set,
        f"缺少登记={sorted(actual_set - listed_set)[:10]}; 多余条目={sorted(listed_set - actual_set)[:10]}",
    )
    report.add("manifest", "MANIFEST.file_count == 文件数", manifest.get("file_count") == len(actual), f"{manifest.get('file_count')} vs {len(actual)}")
    mismatched = []
    for r in actual:
        entry = listed.get(r)
        if not entry:
            continue
        if entry.get("sha256") != sha256_of(ROOT / r):
            mismatched.append(r)
    report.add("manifest", "MANIFEST sha256 全部匹配", not mismatched, f"不匹配: {mismatched[:10]}")
    report.add(
        "manifest",
        "MANIFEST 包含 core 与 platform 层",
        {"CORE", "PLATFORM"} <= set(manifest.get("layers", []) or []),
    )


# ---------------------------------------------------------------------------
# 主流程
# ---------------------------------------------------------------------------
def collect_prompt_files() -> dict[str, Path]:
    prompts: dict[str, Path] = {}
    for path in sorted((ROOT / "prompts/master").glob("*.md")):
        prompts[rel(path)] = path
    for path in sorted((ROOT / "prompts/departments").glob("*.md")):
        prompts[rel(path)] = path
    for path in sorted((ROOT / "prompts/specialists").glob("*.md")):
        prompts[rel(path)] = path
    return prompts


def run(platform_filter: str | None, verbose: bool) -> int:
    report = Report()
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip() if (ROOT / "VERSION").is_file() else ""

    agent_files = collect_agent_files()
    prompt_files = collect_prompt_files()

    check_directories(report)
    check_required_files(report, agent_files, prompt_files)
    yaml_docs = parse_all_yaml(report)
    json_docs = parse_all_json(report)
    check_schemas(report, json_docs, yaml_docs, agent_files)
    agent_ctx = check_agent_ids(report, yaml_docs, agent_files)
    check_task_states(report, json_docs, yaml_docs)
    check_role_references(report, yaml_docs, json_docs, agent_ctx["agents_by_id"], agent_ctx["reg_by_id"], prompt_files)
    check_platform_adapters(report, yaml_docs, version, platform_filter)
    check_versions(report, version, json_docs, yaml_docs)
    check_conflicts(report)
    check_markdown_headers(report)
    check_manifest_integrity(report, json_docs)

    groups_order = [
        "directories",
        "required_files",
        "yaml",
        "json",
        "schema",
        "agent_ids",
        "task_states",
        "role_refs",
        "platforms",
        "versions",
        "conflicts",
        "headers",
        "manifest",
    ]
    groups_present = [g for g in groups_order if any(i["group"] == g for i in report.items)]

    print(f"=== QiYun-AISC-Standard 自动校验 (CORE {version or 'unknown'}"
          + (f", platform={platform_filter}" if platform_filter else "")
          + ") ===")
    total_fail = 0
    for g in groups_present:
        items = [i for i in report.items if i["group"] == g]
        failed = [i for i in items if not i["ok"]]
        total_fail += len(failed)
        status = "PASS" if not failed else "FAIL"
        print(f"[{status}] {g:<14} {len(items) - len(failed)}/{len(items)}")
        if verbose:
            for i in items:
                mark = "ok" if i["ok"] else "FAIL"
                print(f"    - {mark}: {i['item']}" + (f" ({i['detail']})" if i["detail"] and not i["ok"] else ""))

    if total_fail:
        print("\n失败明细：")
        for i in report.failures():
            print(f"  [FAIL][{i['group']}] {i['item']}" + (f" -> {i['detail']}" if i["detail"] else ""))
        print(f"\n结果：FAIL ({len(report.items) - total_fail} passed, {total_fail} failed)")
        return 1
    print(f"\n结果：PASS ({len(report.items)} 项检查全部通过)")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="QiYun-AISC-Standard 自动校验")
    parser.add_argument("--platform", choices=PLATFORM_IDS, help="仅校验指定平台适配")
    parser.add_argument("-v", "--verbose", action="store_true", help="输出通过项明细")
    args = parser.parse_args()
    sys.exit(run(args.platform, args.verbose))


if __name__ == "__main__":
    main()
