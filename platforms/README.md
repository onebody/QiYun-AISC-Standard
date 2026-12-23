# Platforms 三平台适配层

> 文档编号：PLT-000 | 版本：1.0.0 | 层级：PLATFORM

## 1. 结构

```
platforms/
├── workbuddy/   # WorkBuddy 适配（12 个文件）
├── trae/        # Trae Code 适配（12 个文件）
└── qoder/       # Qoder 适配（12 个文件）
```

## 2. 每个平台目录必需文件（11 个必需文件 + platform.yaml）

| 文件 | 用途 |
| --- | --- |
| `platform.yaml` | 机器可读适配清单：适配版本、CORE 兼容区间、必需文件、能力状态 |
| `capabilities.md` | 平台能力说明与未验证能力（TO_VERIFY）清单及降级方案 |
| `agent-config-guide.md` | Agent 配置规范（角色到实例的装配步骤与命名约定） |
| `cto-init-prompt.md` | CTO 初始化提示词（追加在 CORE CTO 提示词之后） |
| `management-roles.yaml` | 常驻管理角色配置（引用 CORE 定义） |
| `specialist-roles.yaml` | 专业角色配置（按需实例化，可扩展） |
| `project-rules.md` | 项目规则配置（CORE/PLATFORM/LOCAL 分层） |
| `tool-permissions.md` | 工具权限说明（L1/L2/L3 映射与最小权限） |
| `skills-and-experts.md` | Skills / 专家模式说明（映射原则与禁用内容） |
| `init-guide.md` | 初始化流程（含验证步骤） |
| `update-guide.md` | 更新与同步流程（含回滚） |
| `acceptance-test.md` | 适配验收测试（逐项可验证） |

## 3. 适配层约束

1. 「platforms/」只可引用 CORE，不得修改 CORE 规则；平台差异只写在本层。
2. 平台特异性能力**不得虚构**；不确定一律标 `TO_VERIFY`，写清验证方法。
3. 三平台必须锁定同一 CORE 版本；差异只允许存在于适配层。
4. 平台初始化只能使用发布的 Release 标签，不得跟随不稳定开发分支。
5. 提示词不能替代真实权限控制：工具权限由操作员按 `tool-permissions.md` 在平台侧实际配置。

## 4. 当前状态

| 平台 | 适配版本 | 能力验证状态 | 平台实例化 |
| --- | --- | --- | --- |
| WorkBuddy | 1.0.0 | 全部 TO_VERIFY（需平台内实测） | 未执行（等待操作员按 init-guide 执行） |
| Trae Code | 1.0.0 | 全部 TO_VERIFY（需平台内实测） | 未执行（等待操作员按 init-guide 执行） |
| Qoder | 1.0.0 | 全部 TO_VERIFY（需平台内实测） | 未执行（等待操作员按 init-guide 执行） |

> 本仓库只提供标准与适配规范，不负责创建任何平台中的实际 Agent 实例。
