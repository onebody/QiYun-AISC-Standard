# Git 初始化与远程推送说明

> 文档编号：DOC-004 | 版本：1.1.0 | 层级：CORE

## 1. 当前状态

本仓库已发布至公开仓库：`https://github.com/onebody/QiYun-AISC-Standard`。

- 当前最新 Release：`v1.1.0`（历史标签 `v1.0.0` 保留且不可移动）
- 发布页：`https://github.com/onebody/QiYun-AISC-Standard/releases`
- 以下命令用于新环境初始化与后续版本发布；对外发布仍需 CEO 明确批准（L3）。

## 2. 本地 Git 初始化

```bash
cd QiYun-AISC-Standard
git init
git add .
git status
git commit -m "chore(release): QiYun-AISC-Standard v1.1.0"
```

> 仓库已包含 `.gitignore`（排除本地临时文件、密钥类文件与 Python 缓存）。

## 3. 创建发布标签

```bash
git tag -a v1.1.0 -m "QiYun-AISC-Standard v1.1.0: 结构化 Handoff + Trae 使用案例"
git tag -l 'v*'
git rev-parse 'v1.1.0^{commit}'
```

标签为不可变的版本锁定依据；平台初始化与更新只使用标签。

## 4. 配置远程仓库（需 CEO 批准后）

### 4.1 内部/私有远程（推荐默认）

```bash
git remote add origin <私有仓库地址>
git branch -M main
git push -u origin main
git push origin v1.1.0
```

### 4.2 公开仓库（L3：必须 CEO 明确批准）

- 公开仓库会使标准文本对所有人可见；请先确认无内部敏感信息（本仓库不含密钥，但仍需负责人复核）。
- 公开前建议：检查 `git log` / 历史文件、确认不含任何凭证或内部地址示例。
- 仅 CEO 明确批准后才可创建公开仓库与推送。

## 5. 推送前检查清单

- [ ] `python3 validation/validate.py` 通过（退出码 0）。
- [ ] `VERSION`、`CHANGELOG.md`、`MANIFEST.json` 版本一致。
- [ ] `git status` 无多余临时文件或本机路径文件。
- [ ] 无 `.env`、密钥、证书、令牌进入暂存区。
- [ ] 已取得对外发布所需的 L3 审批（CEO 明确批准）——若为公开仓库或对外共享。
- [ ] 已按 `governance/change-control.md` 记录本次变更。

## 6. 后续发布流程

1. 修改标准并更新 `VERSION`（MAJOR/MINOR/PATCH）、`CHANGELOG.md`。
2. 重新生成 `MANIFEST.json`：`python3 validation/generate_manifest.py`。
3. 运行 `python3 validation/validate.py` 必须通过。
4. 提交并打标签 `vX.Y.Z`，推送到 `main` 与标签。
5. 在 GitHub 创建 Release（标题、变更说明来自 `CHANGELOG.md`，可附自动生成的源码归档）。
6. 按 `standards/sync-and-update-standard.md` 通知各平台同步；如 `CHANGELOG.md` 标注"需要平台重新初始化"，平台按 `update-guide.md` 执行。

## 7. 回滚

- 标准仓库回滚：`git revert <commit>` 或检出上一标签后提交修复；不得强推覆盖历史标签。
- 平台侧回滚见 `platforms/<platform>/update-guide.md`。
