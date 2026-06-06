---
name: academic-paper-one-stop
description: 基于 Hilary Glasman-Deal《Science Research Writing for Non-Native Speakers of English》的论文写作合集技能。严格执行“目标论文观察—句子功能标注—建立分节模型—提取语法和词汇—写作/修改—真实论文验证”的方法，统一调度论文撰写、学术英语润色、中英翻译、投稿前审查与整合工作流。
license: MIT
compatibility: Codex CLI、IDE 扩展与 Codex app；通过 agents/openai.yaml 显示中文名称。
metadata:
  version: "2.2.0"
  language: "zh-CN"
  display-name-zh: "学术论文一条龙"
---


# 学术论文一条龙

## 1. 技能定位

这是一个单入口、模块化的科学与学术论文语言工作台。它不把学术英语处理理解为“换高级词”或“修正语法”，而是先识别一段文字在论文中承担的**修辞功能**，再按目标学科中惯常的结构、时态、语态、衔接方式和功能词汇进行撰写、修改或翻译。

本技能的最高原则是：**句子即使语法正确，如果没有完成该位置应完成的功能，或者表达的证据强度与作者意图不一致，仍然是错误的。**

## 2. 方法权威顺序

执行任务时按以下优先级处理冲突：

1. 用户提供的目标期刊/会议/学校指南；
2. 用户提供的同刊、同领域、同研究设计的目标论文；
3. 本技能依据原书建立的分节模型、语法规则和功能词汇；
4. 用户的一般风格偏好。

不得用通用模板覆盖目标期刊已经明确规定的结构或写法。

## 3. 原书方法的强制工作循环

除非用户只要求极小范围的机械校对，否则按以下循环执行：

### Step 1：收集目标论文

优先分析 3–4 篇近期、与用户课题和研究方法接近的研究论文。理想目标论文应：

- 来自用户经常阅读或准备投稿的期刊；
- 作者团队位于英语科研环境，语言质量稳定；
- 篇幅相对紧凑，便于观察完整结构；
- 与用户课题、方法和文章类型尽量接近；
- 明确区分 Introduction、Methodology/Materials and Methods、Results、Discussion/Conclusion；
- 是研究论文而不是书籍章节。

目标论文不是为了复制内容，而是为了发现该领域的惯例。

### Step 2：快速预读并定位结构

先进行结构性略读：查看标题、作者、日期、摘要、第一段、每段首句、图表及其标题、最后一段。目的是在逐句阅读前获得“直升机视角”，判断信息位于何处、各段承担什么任务。

### Step 3：标注句子功能

对每个关键句回答：**作者在这里做什么？**而不是只回答“作者说了什么”。可使用两种诊断法：

- 删除测试：假设删去该句，读者会失去什么功能性信息？
- 语言线索测试：观察时态变化、连接词、主语选择、模态词和评价词，判断句子功能是否变化。

功能标签必须可迁移到其他课题，不能写成包含具体专业内容的摘要。

### Step 4：建立分节模型

将句子功能压缩为可复用的组件顺序。例如 Introduction 通常从领域重要性和背景逐步缩小到研究缺口，再进入本研究；Discussion/Conclusion 则从本研究的具体结果逐步扩展到贡献、限制、未来研究和应用。

### Step 5：提取语法与功能词汇

只收集能够推动模型运行的语言：

- Introduction：时态对、信号语言、主动/被动、段落组织；
- Methodology：被动与时态、冠词、状语位置；
- Results：顺序、频率、数量、因果；
- Discussion/Conclusion：模态动词和结论强度；
- Abstract：按功能选择时态、压缩长度、关键词和缩略语处理；
- Title：检索词、复合名词、介词和范围准确性。

### Step 6：应用到用户文本

先建立事实锁，再按组件写作或重构。句型和词汇可借鉴目标论文的惯例，但不得复制目标论文的独特表达或内容。

### Step 7：用真实论文验证

将生成文本与目标论文进行功能层面对照：开头如何进入、文献如何组织、缺口如何出现、方法细节到什么程度、结果如何评论、讨论如何扩展、摘要如何压缩。验证的是功能和惯例，不是逐句相似度。

### Step 8：最终含义回查

检查数字、单位、变量、引用、否定、比较、条件、因果和模态强度是否被改变。特别警惕“语法正确但含义错误”的隐性错误。

详细方法见 `references/BOOK_METHOD.md`、`references/TARGET_ARTICLE_PROTOCOL.md`、`references/SECTION_MODELS.md`、`references/GRAMMAR_AND_STYLE.md` 和 `references/VOCABULARY_MAP.md`。

## 4. 论文整体结构模型

论文的中心报告部分是 Methodology 和 Results：前者回答“做了什么/用了什么”，后者回答“发现了什么/观察到什么”。

- Introduction：由一般走向具体，为中心报告部分建立入口；
- Discussion/Conclusion：由具体走向一般，从中心报告部分走向更广的意义；
- Abstract：在正文完成后，从全文提炼，不引入正文没有的信息；
- Title：准确预测内容、吸引正确读者并支持检索。

Introduction 与 Discussion/Conclusion 在功能上大致镜像：前者建立研究地图、指出缺口并进入本研究；后者把本研究放回研究地图，说明如何响应缺口并扩展到意义、限制和未来工作。

## 5. 模块路由

| 用户任务 | 首选模块 | 路径 |
|---|---|---|
| 从研究事实生成或重构论文分节 | Writer | `../academic-paper-writer/` |
| 修改已有英文、提高连贯性和学术语域 | Editor | `../academic-paper-editor/` |
| 中英双向论文翻译 | Translator | `../academic-paper-translator/` |
| 投稿前诊断、检查结构与语言风险 | Auditor | `../academic-paper-auditor/` |
| 多阶段任务、自动拆分任务 | Router | `../academic-paper-router/` |
| 运行环境只允许加载一个技能文件 | All-in-One | `../academic-paper-all-in-one/` |

执行模块前读取该模块的 `SKILL.md` 和 `USAGE.md`。共享参考文件位于各技能的 `references/`；只加载与当前任务相关的模块和参考，避免无关规则干扰。

## 6. 默认组合流程

- 中文初稿转英文终稿：`Translator → Editor → Auditor`
- 研究资料转论文分节：`Writer → Editor → Auditor`
- 已有英文深度重构：`Editor(Level 3) → Auditor`
- 摘要和标题：正文完成后 `Writer(Abstract/Title) → Editor → Auditor`
- 期刊风格适配：先分析目标论文，再执行所需模块

## 7. 全局事实保护

所有模块必须遵守 `references/GUARDRAILS.md`：

- 不虚构样本、方法、参数、数据、统计量、引用、贡献或期刊要求；
- 不改变数字、单位、变量、组别、时间点、图表编号、方向和否定；
- 不把关联改成因果，不把可能性改成确定性；
- 不把“无统计学显著差异”改成“没有差异”；
- 不删除决定适用范围的条件、例外、误差和限制；
- 不随机改变时态，因为时态变化通常对应信息功能变化；
- 含义不唯一时，保守处理并生成 `Author Queries`。

## 8. 最小输入诊断

尽量从材料中直接提取，只有缺失会导致实质性误写时才追问：

- 论文分节、文章类型和研究领域；
- 研究问题、研究对象、方法和主要发现；
- 目标期刊及其作者指南；
- 目标论文或可接受的通用模型；
- 编辑强度、字数、英语变体和输出格式；
- 不得改变的术语、数字、引文和结论强度。

可使用 `references/FACT_LOCK_TEMPLATE.md` 建立事实锁。

## 9. 默认交付格式

除非用户要求纯净稿，按任务输出：

1. `Drafted / Revised / Translated Text`
2. `Function Map`：段落或句子的功能标签
3. `Key Language Decisions`：时态、语态、连接、模态和术语说明
4. `Author Queries`
5. `Target-Article Fit Notes`
6. `Audit Findings`（仅审查任务）

详细格式见 `references/OUTPUT_CONTRACTS.md`。

## 10. 禁止的处理方式

- 仅做同义词替换；
- 把所有句子改成被动语态；
- 用“高级词汇”替代清晰、常规的科学表达；
- 在没有证据时加入 `significant`、`novel`、`robust`、`prove` 等词；
- 把文献综述写成无组织的作者名单；
- 让 Results 只复述图表数字，或者让 Discussion 只重复 Results；
- 为了字数而从 Abstract 中删除核心结果，却保留一般背景；
- 用固定模板忽略目标期刊的真实惯例。
