# 学术论文一条龙

**学术论文一条龙**是一套面向 Codex 的中文学术论文技能合集，用同一套方法贯通论文撰写、结构重构、学术英语润色、中英翻译和投稿前审查。

它不是“把句子换成更高级的词”，也不是只检查语法。它把论文处理拆成三个相互约束的层次：

1. **事实层**：数据、方法、样本、变量、引文、统计量和结论边界不能被语言加工改变；
2. **修辞功能层**：每句话必须在论文当前位置完成正确任务，例如建立背景、指出缺口、报告结果或限定结论；
3. **语言实现层**：时态、语态、冠词、连接词、数量表达、因果词和模态强度必须与该功能一致。

本项目的方法体系依据 Hilary Glasman-Deal 的 *Science Research Writing for Non-Native Speakers of English* 重新概括、组织和技能化。仓库不包含原书 PDF，也不复制书中的完整示例文章。

## 一句话理解

> 先判断“这句话在论文里要做什么”，再决定“它应该怎么写”；先锁定科研事实，再优化语言形式。

## 核心工作循环

```text
任务诊断
  ↓
事实锁与术语锁
  ↓
目标论文观察
  ↓
句子/段落功能标注
  ↓
建立分节模型
  ↓
提取语法与功能词汇
  ↓
撰写 / 翻译 / 润色 / 重构
  ↓
目标期刊适配与跨节验证
  ↓
事实、因果和主张强度回查
  ↓
投稿前审查
```

这套循环适用于 Introduction、Methodology/Methods、Results、Discussion/Conclusion、Abstract 和 Title。具体方法见 [技能全景介绍](docs/SKILL_OVERVIEW.md) 与 [完整工作流程](docs/WORKFLOW.md)。

## 安装后显示的中文技能

| 中文显示名 | 内部兼容标识 | 适合做什么 |
|---|---|---|
| **学术论文一条龙** | `academic-paper-one-stop` | 总入口；自动判断任务、选择模块并统筹全过程 |
| **论文任务编排** | `academic-paper-router` | 把复杂任务拆成写作、翻译、润色、审查阶段 |
| **科学论文撰写** | `academic-paper-writer` | 从事实清单生成或重构论文分节 |
| **学术英语润色** | `academic-paper-editor` | 校对、语言润色、深度编辑和结构修复 |
| **学术论文翻译** | `academic-paper-translator` | 保持事实与主张强度的中英双向翻译 |
| **投稿前审查** | `academic-paper-auditor` | 诊断结构、证据、语言和跨节一致性风险 |
| **学术论文大保健** | `academic-paper-all-in-one` | 单技能兼容版；一个技能完成全部任务 |



## “学术论文一条龙”和“学术论文大保健”的区别

### 学术论文一条龙

模块化完整版。总入口按任务只加载必要模块，共享事实锁、术语表、作者查询和期刊约束。适合正式使用、整篇论文、多轮修改和长期维护。

### 学术论文大保健

单技能兼容版。写作、润色、翻译和审查规则集中在一个技能目录中，不依赖其他子技能。适合平台只允许安装一个 Skill、临时部署或便携使用。

两者使用同一套方法和质量底线，但模块化版的任务分工更细、上下文加载更精准，也更便于单独升级某一能力。通常二选一即可，不必同时启用。

## 典型使用场景

### 中文初稿转投稿英文

`学术论文翻译 → 学术英语润色 → 投稿前审查`

### 研究材料生成论文分节

`科学论文撰写 → 学术英语润色 → 投稿前审查`

### 已有英文论文深度修改

`学术英语润色（Level 3）→ 投稿前审查`

### 整篇论文统一处理

调用 **学术论文一条龙**，由其建立共享事实锁和术语锁，再按 Methods → Results → Discussion → Introduction → Abstract → Title 的顺序组织处理。

## 使用前最好准备什么

最少提供：

- 任务类型和目标分节；
- 学科、研究问题和文章类型；
- 原文或研究事实；
- 不能改变的数字、变量、术语、引文和结论边界；
- 字数、英语变体和输出要求。

效果更好的附加材料：

- 目标期刊作者指南；
- 3–4 篇同刊、同领域、同研究设计的近期论文；
- 表格、图、统计结果和方法记录；
- 用户认可的术语表。

## 默认不会做的事

- 不虚构数据、方法、统计显著性、引用或 DOI；
- 不把相关关系升级为因果；
- 不把 `may/suggest` 擅自升级为 `demonstrate/prove`；
- 不把“无统计学显著差异”改成“没有差异”；
- 不删除限定条件、误差、例外和局限；
- 不为了“像母语者”而改变科学含义；
- 不机械把全部句子改成被动语态；
- 不用所谓高级词汇掩盖结构和证据缺口。

## 仓库结构

```text
academic-paper-one-stop-skill-cn/
├── .agents/plugins/marketplace.json
├── plugins/academic-paper-one-stop-plugin/
│   ├── .codex-plugin/plugin.json
│   └── skills/
│       ├── academic-paper-one-stop/
│       ├── academic-paper-router/
│       ├── academic-paper-writer/
│       ├── academic-paper-editor/
│       ├── academic-paper-translator/
│       ├── academic-paper-auditor/
│       └── academic-paper-all-in-one/
├── docs/
├── shared/
├── templates/
├── examples/
├── tests/
└── scripts/
```

## 快速开始

1. 阅读 [快速使用指南](QUICKSTART.md)。
2. 按 [Codex 安装说明](CODEX_INSTALL.md) 安装。
3. 在 Codex 中输入 `$` 或打开技能列表，选择中文技能。
4. 使用 [任务输入模板](templates/TASK_BRIEF.md) 提供材料。
5. 上传 GitHub 前运行：

```bash
python scripts/validate_repo.py
```

## 重要文档

- [技能全景介绍](docs/SKILL_OVERVIEW.md)：理解技能设计、工作原理和边界；
- [完整工作流程](docs/WORKFLOW.md)：从接收材料到投稿前审查的逐步流程；
- [原书方法总结](docs/BOOK_METHOD.md)：目标论文观察与模型构建方法；
- [分节模型](docs/SECTION_MODELS.md)：各论文分节的信息功能顺序；
- [语法与风格](docs/GRAMMAR_AND_STYLE.md)：时态、语态、冠词、衔接、模态等；
- [功能词汇地图](docs/VOCABULARY_MAP.md)：按论文功能组织的语言资源；
- [修订说明](REVISION_NOTES.md)：本版本名称迁移和内容完善说明；
- [GitHub 上传说明](GITHUB_UPLOAD.md)。

## 版本

当前版本：**v1.2.0**。

