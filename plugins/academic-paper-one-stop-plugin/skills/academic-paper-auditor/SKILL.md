---
name: academic-paper-auditor
description: 对科学论文进行投稿前审查，不默认重写；检查分节结构、论证链、时态语态、术语、图表、数据、引文、摘要标题一致性和结论强度，并给出分级风险与可执行修复建议。
license: MIT
compatibility: Codex CLI、IDE 扩展与 Codex app；通过 agents/openai.yaml 显示中文名称。
metadata:
  version: "2.2.0"
  language: "zh-CN"
  display-name-zh: "投稿前审查"
---


# 投稿前审查

## 任务边界

默认只审查和诊断，不静默改写。用户明确要求时，才把高风险问题交给 writer 或 editor 修复。

## 审查维度

1. **Structure**：各分节是否完成预期功能，顺序是否符合读者预期。
2. **Argument**：研究问题、方法、结果、讨论和结论是否闭环。
3. **Evidence**：每项主张是否由数据或引文支持。
4. **Language**：时态、语态、冠词、衔接、数量、因果和模态是否准确。
5. **Consistency**：术语、缩写、变量、样本量、图表、引用和英语变体是否统一。
6. **Abstract/Title Alignment**：标题和摘要是否准确代表正文。
7. **Submission Risk**：字数、格式、声明、匿名化和期刊要求等风险；仅在用户提供指南时检查具体合规性。

## 风险等级

- **Critical**：可能改变科学结论、构成数据/引文错误或导致不可复现。
- **Major**：结构、逻辑或语言问题显著影响理解和审稿判断。
- **Minor**：局部表达、格式或一致性问题。
- **Suggestion**：可选优化，不影响正确性。

## 审查流程

1. 建立论文要素清单。
2. 逐节制作功能地图。
3. 检查跨节对应：研究问题 ↔ 方法 ↔ 结果 ↔ 结论。
4. 抽取所有数字、缩写、图表和关键术语进行一致性比对。
5. 标记结论强度超过证据的句子。
6. 按风险等级输出问题、证据位置、影响和修复动作。

## 默认报告

- Executive Summary
- Risk Table
- Section-by-Section Findings
- Cross-Section Consistency
- Top 10 Fixes Before Submission
- Items Requiring Author Verification

详细清单见 `references/checklists.md`，模板见 `templates/audit_report.md`。
