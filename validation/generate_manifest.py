#!/usr/bin/env python3
"""生成/刷新仓库根 MANIFEST.json（版本、目录、平台、文件 sha256 清单）。

用法：
    python3 validation/generate_manifest.py
    python3 validation/generate_manifest.py --generated-at 2026-12-24T00:00:00+08:00

说明：运行后请执行 python3 validation/validate.py 复核。
"""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TZ = timezone(timedelta(hours=8))

DIRECTORY_PURPOSES = [
    ("governance", "治理体系：组织章程、治理规则、权限矩阵、审批、安全、Agent 生命周期、风险、变更控制"),
    ("standards", "工程标准：软件工程、质量门禁、提示词、版本、同步、上下文隔离、文档"),
    ("organization", "组织架构：架构图、角色目录、部门定义、动态编制政策"),
    ("agents", "Agent 定义：常驻管理角色、部门专业角色（YAML）、注册表与能力域目录"),
    ("prompts", "提示词：CTO 总控、常驻管理角色与部门负责人、专业角色"),
    ("protocols", "协议：QATP 完整协议、任务状态机、交接、报告与证据、升级"),
    ("workflows", "生命周期与工作流：G0-G5 总览、门禁、新项目/功能/Bug/重构/审计/测试/发布"),
    ("templates", "模板：任务、PRD、ADR、审批、交接、各类报告、Agent 定义、项目初始化"),
    ("schemas", "JSON Schema：任务、Agent、审批、测试报告、平台适配清单、仓库清单"),
    ("platforms", "三平台适配（workbuddy / trae / qoder）：能力、配置、提示词、角色、规则、权限、初始化/更新/验收"),
    ("examples", "合法示例文件与说明"),
    ("validation", "自动校验脚本、校验项说明、验收测试计划"),
    ("docs", "仓库说明：架构、目录、快速开始、Git/发布、术语表"),
    ("agents/management", "常驻管理角色定义"),
    ("agents/product", "产品部专业角色定义"),
    ("agents/architecture", "架构部专业角色定义"),
    ("agents/design", "设计部专业角色定义"),
    ("agents/engineering", "工程部专业角色定义"),
    ("agents/qa", "质量部专业角色定义"),
    ("agents/security", "安全部专业角色定义"),
    ("agents/devops", "运维部专业角色定义"),
    ("agents/delivery", "交付部专业角色定义"),
    ("prompts/master", "CTO 总控提示词"),
    ("prompts/departments", "常驻管理角色与部门负责人提示词"),
    ("prompts/specialists", "专业角色提示词"),
    ("platforms/workbuddy", "WorkBuddy 平台适配"),
    ("platforms/trae", "Trae Code 平台适配"),
    ("platforms/qoder", "Qoder 平台适配"),
]

EXCLUDED_DIR_PARTS = {".git", "__pycache__", ".pytest_cache"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".zip"}


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def category_of(rel_path: str) -> str:
    parts = rel_path.split("/")
    if len(parts) == 1:
        return "root"
    if parts[0] == "platforms" and len(parts) > 2:
        return f"platform:{parts[1]}"
    if parts[0] == "agents" and len(parts) > 2:
        return f"agents:{parts[1]}"
    if parts[0] == "prompts" and len(parts) > 2:
        return f"prompts:{parts[1]}"
    return parts[0]


def build_manifest(generated_at: str) -> dict:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    files = []
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue
        if any(part in EXCLUDED_DIR_PARTS for part in path.parts):
            continue
        if path.suffix.lower() in EXCLUDED_SUFFIXES:
            continue
        r = path.relative_to(ROOT).as_posix()
        if r == "MANIFEST.json":
            continue
        files.append(
            {
                "path": r,
                "sha256": sha256_of(path),
                "layer": "PLATFORM" if r.startswith("platforms/") else "CORE",
                "category": category_of(r),
            }
        )
    return {
        "schema_version": "1.0.0",
        "name": "QiYun-AISC-Standard",
        "description": "QiYun AI Software Company 公共标准仓库（WorkBuddy / Trae Code / Qoder 的唯一公共标准源）",
        "version": version,
        "protocol_version": "1.0.0",
        "generated_at": generated_at,
        "layers": ["CORE", "PLATFORM", "LOCAL"],
        "platforms": ["workbuddy", "trae", "qoder"],
        "directories": [{"path": p, "purpose": purpose} for p, purpose in DIRECTORY_PURPOSES],
        "file_count": len(files),
        "files": files,
        "changelog_ref": "CHANGELOG.md",
        "validation": {
            "script": "validation/validate.py",
            "command": "python3 validation/validate.py",
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="生成 MANIFEST.json")
    parser.add_argument(
        "--generated-at",
        default=None,
        help="ISO 8601 时间（默认使用当前北京时间，格式 YYYY-MM-DDTHH:MM:SS+08:00）",
    )
    args = parser.parse_args()
    generated_at = args.generated_at or datetime.now(TZ).strftime("%Y-%m-%dT%H:%M:%S+08:00")
    manifest = build_manifest(generated_at)
    out = ROOT / "MANIFEST.json"
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"已生成 {out.relative_to(ROOT)}: version={manifest['version']}, files={manifest['file_count']}")


if __name__ == "__main__":
    main()
