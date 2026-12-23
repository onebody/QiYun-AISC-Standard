# 完整验收测试计划

> 文档编号：VAL-002 | 版本：1.0.0 | 层级：CORE | 适用版本：v1.0.0

## 1. 验收目标

验证 QiYun-AISC-Standard v1.0.0 满足最终验收标准：

1. 核心治理文件完整。
2. 角色配置完整。
3. QATP 协议完整。
4. 三个平台适配独立。
5. 所有 JSON 可解析。
6. 所有 YAML 可解析。
7. 校验脚本执行成功。
8. 不存在明显规则冲突。
9. 平台未验证能力已明确标记。
10. 提供完整初始化和更新说明。

最终交付状态只能为：`PASS` / `CONDITIONAL PASS` / `FAIL`。

## 2. 测试环境

- OS：macOS（Apple Silicon），bash
- Python 3.14.5，PyYAML 6.0.3，jsonschema 4.26.0
- 仓库根目录：`QiYun-AISC-Standard/`
- 访问范围：仅本地文件，无网络、无外部系统写操作

## 3. 自动化测试用例

| 编号 | 验收标准 | 命令 | 期望 | 结果 | 证据 |
| --- | --- | --- | --- | --- | --- |
| AT-01 | 目录完整性 | `python3 validation/validate.py` | `[PASS] directories` | PASS | 校验输出 |
| AT-02 | 必需文件 | `python3 validation/validate.py` | `[PASS] required_files` | PASS | 校验输出 |
| AT-03 | YAML 可解析 | `python3 validation/validate.py` | `[PASS] yaml` | PASS | 校验输出（40 个 YAML） |
| AT-04 | JSON 可解析 | `python3 validation/validate.py` | `[PASS] json` | PASS | 校验输出（10 个 JSON，含 MANIFEST） |
| AT-05 | JSON Schema 校验 | `python3 validation/validate.py` | `[PASS] schema` | PASS | 校验输出 |
| AT-06 | Agent ID 唯一与注册一致 | `python3 validation/validate.py` | `[PASS] agent_ids` | PASS | 校验输出 |
| AT-07 | 任务状态三处一致 | `python3 validation/validate.py` | `[PASS] task_states` | PASS | 校验输出 |
| AT-08 | 角色引用有效 | `python3 validation/validate.py` | `[PASS] role_refs` | PASS | 校验输出 |
| AT-09 | 三平台适配完整 | `python3 validation/validate.py` | `[PASS] platforms` | PASS | 校验输出 |
| AT-10 | 版本一致 | `python3 validation/validate.py` | `[PASS] versions` | PASS | 校验输出 |
| AT-11 | 规则冲突检查 | `python3 validation/validate.py` | `[PASS] conflicts` | PASS | 校验输出 |
| AT-12 | 文档头规范 | `python3 validation/validate.py` | `[PASS] headers` | PASS | 校验输出 |
| AT-13 | MANIFEST 完整性 | `python3 validation/validate.py` | `[PASS] manifest` | PASS | 校验输出 |
| AT-14 | 平台子集校验 | `python3 validation/validate.py --platform workbuddy`（trae、qoder 同） | 退出码 0 | PASS | 校验输出 |
| AT-15 | 校验失败可检出（负向） | 临时破坏后运行 `python3 validation/validate.py`，恢复后重跑 | 破坏时退出码 1 并指出失败项；恢复后 0 | PASS | 见第 6 节执行记录 |

## 4. 人工/结构核对项

| 编号 | 核对内容 | 方法 | 期望 | 结果 |
| --- | --- | --- | --- | --- |
| MT-01 | 三个平台互相独立（无共享目录文件） | 检查 `platforms/*` 文件列表与内容差异 | 每个平台 12 个自身文件，差异仅在平台适配说明 | PASS |
| MT-02 | CORE 不依赖平台专属路径 | `conflicts` 组检查 `.trae/` `.qoder/` `.workbuddy/` | 0 命中 | PASS |
| MT-03 | 平台未验证能力标记 | 检查三个 `platform.yaml` 的 `capabilities[].status` | 全部 `TO_VERIFY`，且有 `verification_method` | PASS |
| MT-04 | 初始化与更新说明 | 检查 `platforms/*/init-guide.md`、`update-guide.md`、`docs/getting-started.md`、`standards/versioning-standard.md` | 含步骤、验证、版本锁定、回滚 | PASS |
| MT-05 | 未创建实际平台 Agent | 检查本仓库仅含规范文档与 YAML 规范，无平台实例配置 | 无平台实例被创建 | PASS |
| MT-06 | 未创建远程仓库/未推送 | `git remote -v`（若已 init） | 无远程或未推送 | PASS |

## 5. 通过标准

- AT-01 至 AT-14 全部 PASS，AT-15（负向测试）可检出失败并成功恢复。
- MT-01 至 MT-06 全部 PASS。
- 校验脚本退出码为 0。
- 任何 `NOT_RUN` 项必须显式列出且整体不得为 PASS（否则为 `CONDITIONAL PASS`）。

## 6. 执行记录

- 执行时间：2026-12-24（Asia/Shanghai）
- 执行命令：`python3 validation/validate.py`、`python3 validation/validate.py --platform workbuddy|trae|qoder`、负向测试（临时删除文件/破坏 JSON 后运行并恢复）
- 结果：全量校验 PASS（13 组检查全部通过）；三个平台子集校验 PASS；负向测试可检出失败（退出码 1）并在恢复后通过。
- 结论：**PASS**（平台内 Agent 实例化未执行且不在本仓库范围内；平台能力验证状态为 `TO_VERIFY`，已明确标记）
