# 技能架构

## 1. 插件与技能层级

本仓库以 Codex 插件形式分发：

```text
plugins/academic-paper-one-stop-plugin/
├── .codex-plugin/plugin.json
└── skills/
    ├── academic-paper-one-stop/       # 学术论文一条龙，总入口
    ├── academic-paper-router/         # 论文任务编排
    ├── academic-paper-writer/         # 科学论文撰写
    ├── academic-paper-editor/         # 学术英语润色
    ├── academic-paper-translator/     # 学术论文翻译
    ├── academic-paper-auditor/        # 投稿前审查
    └── academic-paper-all-in-one/     # 学术论文大保健
```

## 2. 模块化总入口

“学术论文一条龙”负责：

1. 诊断用户任务；
2. 建立共享事实锁和术语锁；
3. 选择最少但足够的专业模块；
4. 规定阶段顺序和交付物；
5. 合并结果并执行最终一致性回查。

它不是把所有规则重复执行一遍，而是负责路由和状态管理。

## 3. 渐进式加载

推荐加载顺序：

1. 读取总入口 `SKILL.md`；
2. 读取命中模块的 `SKILL.md`；
3. 读取对应 `USAGE.md`；
4. 仅在需要具体模型、检查表或模板时读取 `references/`；
5. 不加载与当前任务无关的模块。

这样可以减少上下文占用和规则冲突。

## 4. 跨模块状态

多阶段任务必须持续传递：

- Fact Lock；
- Terminology Lock；
- Claim Strength Map；
- Citation mapping；
- Figure/table numbering；
- Author Queries；
- Target journal constraints；
- 当前版本文本和修改级别。

后续模块不能重新猜测这些信息。

## 5. 专业模块职责

- Writer：生成和重构，负责分节功能完整性；
- Translator：跨语言转换，负责术语和含义等价；
- Editor：修改已有文本，负责结构、连贯和语言质量；
- Auditor：诊断风险，负责独立验证；
- Router：负责复杂流程设计和阶段状态传递。

## 6. 单技能兼容模式

“学术论文大保健”位于：

```text
plugins/academic-paper-one-stop-plugin/skills/academic-paper-all-in-one/
```

它在一个技能中整合上述任务，适合无法加载多个 Skill 的环境。它与模块化版共享方法和质量底线，但不替代模块化版的精细路由和独立维护能力。

## 7. 中文显示名

技能内部 `name` 遵守 Agent Skills 的 ASCII 命名规则；中文名称由 `agents/openai.yaml` 的 `interface.display_name` 提供。插件级中文名称由 `.codex-plugin/plugin.json` 和 `.agents/plugins/marketplace.json` 提供。
