# 仓库指令入口/Repository Instructions

维护本仓库前，先读取同目录的 [[00 知识仓库维护规则 - Knowledge Repository Guidelines|知识仓库维护规则（Knowledge Repository Guidelines）]] 全文，再按其中的组织、命名和引用规则执行当前任务。

## AI 权限管理/AI Permissions

所有接入本仓库的 AI 均须先确认自身身份与对应权限范围；未经用户明确授权，严禁越权修改只读目录或文件。

### Codex 权限/Codex Permissions

- **常规可写范围**：允许创建、修改或删除 `Codex output/` 目录内的文件（如 `Codex output/CSharp/`、`Codex output/Unity/`、`Codex output/Crime Expansion 实战/`）。
- **本次对话授权**：在用户授予此权限的 Codex 对话中，Codex 接手 Gemini 的工作，可在 `Gemini output/` 内创建目录、新建和修改文件。按下文的 Gemini 工作流程，依据仓库维护规则整理和校验 `Codex output/` 中的文件，再写入或更新对应的 Gemini 输出目录。
- **只读范围**：除适用于当前对话的可写范围和用户明确授权的本次权限登记外，仓库内其余所有文件与目录（如 `AGENTS.md`、`00 知识仓库维护规则 - Knowledge Repository Guidelines.md`、根目录 `CSharp/`、`Unity/`、`Crime Expansion 实战/` 与 `2026-11-30 上轮备份 - Previous Round Backup/`）均为**只读权限**，严禁新建、编辑、移动或删除。

### Gemini 权限/Gemini Permissions

- **可写范围**：负责将 Codex 传入 `Codex output/` 的文件修改、校验至完全符合 [[00 知识仓库维护规则 - Knowledge Repository Guidelines|知识仓库维护规则（Knowledge Repository Guidelines）]] 后，写入或更新到 `Gemini output/CSharp/`、`Gemini output/Unity/` 与 `Gemini output/Crime Expansion 实战/` 文件夹（目标子目录不存在时可按需创建）。
- **只读范围**：除上述 `Gemini output/CSharp/`、`Gemini output/Unity/` 与 `Gemini output/Crime Expansion 实战/` 输出目录外，仓库内其余文件与目录（包括 `Codex output/`、根目录 `CSharp/`、`Unity/` 与 `Crime Expansion 实战/`、`00 知识仓库维护规则 - Knowledge Repository Guidelines.md`、`2026-11-30 上轮备份 - Previous Round Backup/` 及本文件 `AGENTS.md`）未经用户明确指令均为**只读权限**，不得擅自修改、移动或删除。

#### 实战课写作任务/Project Lesson Writing

目前仅在 `Gemini output/Crime Expansion 实战/` 的实战课采用老师带着初学者一起做的口吻。用自然的过渡承接读者刚完成的操作，先说明接下来要解决什么问题，再带着读者动手，交代代码写在哪里、做完怎样验收。按实际编写顺序逐个讲解函数，把各函数的代码和说明放在一起。首次用到下一步才实现的辅助方法时，先简短说明它的用途。比如「好的！刚才我们已经能判断一格能不能走了。接下来我们来看 `FindPath`，就在 `IsWalkable` 下面把这个方法一次写完。」

### 其他 AI 权限/Other AI Permissions

- 未在本节单独授予写权限的其他 AI，对本仓库所有文件与目录默认仅拥有**只读权限**；如需写入，须先由用户明确指定权限范围。
