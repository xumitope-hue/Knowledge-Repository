# Crime Expansion 实战维护指令/Crime Expansion Lessons Instructions

维护 `Crime Expansion 实战/` 目录前，先确认已读取根目录 [[00 知识仓库维护规则 - Knowledge Repository Guidelines|知识仓库维护规则]]。

## 写作口吻与教学节奏/Teaching Voice and Pacing

- 本目录的实战课采用**老师带着初学者一起做的口吻**。
- 用自然的过渡承接读者刚完成的操作，先说明接下来要解决什么问题，再带着读者动手，交代代码写在哪里、做完怎样验收。
- 按实际编写顺序逐个讲解函数，把各函数的代码与文字说明放在一起；首次用到下一步才实现的辅助方法时，先简短说明它的用途（例如：“好的！刚才我们已经能判断一格能不能走了。接下来我们来看 `FindPath`，就在 `IsWalkable` 下面把这个方法一次写完。”）。

## 源码唯一事实来源与路径规范/Source of Truth and Paths

- 本目录的 C# 代码统一以 `NS_DEMO-GPT/Assets/Scripts/` 下的现有 `.cs` 文件为唯一来源。
- 每个代码块必须是对应文件中连续的原始代码行，逐字保留声明、语句、注释、缩进、空行和换行；分步讲解时在正文注明文件和插入位置，并交代源码本身的问题与运行前提。
- 交付前逐块与实际 `.cs` 文件比对，确认分段代码按源码顺序拼接后与整文件完全一致，并复核 Inspector 字段和验收现象。
- **可移植路径约定**：正文引用工程文件时统一用工程相对路径（如 `` `NS_DEMO-GPT/Assets/Scripts/RoundManager.cs` ``），避免在各处硬编码机器专属绝对路径；统一在 [[Crime Expansion 实战/00 实战目录 - Crime Expansion Lessons Index|00 实战目录]] 说明参考本地根目录。

## 元数据与跨领域引用/Frontmatter and Cross-Links

- Frontmatter 统一标记 `domain: CrimeExpansion`、`type: lesson`（目录为 `index`）。
- 凡涉及通用语法、集合或 Unity 组件/API，直接在步骤旁双链至 [[CSharp/00 知识目录 - CSharp Topic Index|CSharp]] 与 [[Unity/00 知识目录 - Unity Topic Index|Unity]] 的对应具体小节。
