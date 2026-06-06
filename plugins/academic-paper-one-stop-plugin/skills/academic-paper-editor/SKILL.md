---
name: academic-paper-editor
description: 对科学和学术英文进行校对、语言润色、深度编辑和结构重构；以句子功能、证据强度、段落连贯性和事实保护为核心，输出修订稿、修改说明和作者查询。
license: MIT
compatibility: Codex CLI、IDE 扩展与 Codex app；通过 agents/openai.yaml 显示中文名称。
metadata:
  version: "2.2.0"
  language: "zh-CN"
  display-name-zh: "学术英语润色"
---


# 学术英语润色

## 编辑级别

- **Level 1 — Proofreading**：拼写、语法、标点、大小写、格式和明显搭配错误。
- **Level 2 — Language polishing**：在不改变结构和科学含义的前提下，提高自然度、简洁度、衔接和学术语域。
- **Level 3 — Substantive editing**：重排句段、补足逻辑接口、校准修辞功能和结论强度；任何科学内容不确定处必须提出作者查询。

用户未指定时，默认 Level 2；若原文存在结构性问题，可提出 Level 3 建议但不静默改写科学逻辑。

## 编辑顺序：先宏观，后微观

1. 冻结数字、单位、变量、引用和关键术语。
2. 标注每句的功能。
3. 检查分节模型和信息顺序。
4. 检查段落主题、句间连接和指代。
5. 检查主张—证据—限定关系。
6. 校准时态、语态、冠词、介词、单复数和修饰语。
7. 删除重复、空壳表达和无信息名词化。
8. 统一术语、缩写、符号、图表和英语变体。
9. 回查修改是否改变科学含义。

## 功能优先原则

一个语法正确的句子仍可能在论文中“功能错误”。例如：

- 文献综述没有导向缺口。
- 方法只说做了什么，没有给出可复现条件或选择理由。
- Results 混入超出数据的机制解释。
- Discussion 只重复结果，没有与文献或研究问题建立关系。
- Abstract 出现正文没有的新主张。

编辑时先解决这些问题，再处理表面语言。

## 事实与强度保护

- `associated with` 不改成 `caused`。
- `suggests` 不改成 `demonstrates`，除非证据充分且用户授权。
- `no statistically significant difference` 不等于 `no difference`。
- 不删除置信区间、误差、范围、条件、例外和局限。
- 不擅自把过去时结果改为现在时普遍规律。

## 默认输出

### 纯净修订稿

提供可直接使用的全文。

### 关键修改说明

只列高价值修改，分类为：

- Structure/Logic
- Cohesion
- Claim Strength
- Grammar/Usage
- Terminology/Consistency

### Author Queries

用编号列出需要作者确认的问题，明确说明为什么影响科学含义。

详细协议见 `references/editing_protocol.md`，报告模板见 `templates/revision_report.md`。
