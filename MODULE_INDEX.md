# 技能模块索引

## 1. 学术论文一条龙

路径：`plugins/academic-paper-one-stop-plugin/skills/academic-paper-one-stop/`

模块化总入口。负责理解任务、建立共享事实状态、选择必要模块并统筹最终一致性。

适合：整篇论文、多阶段任务、不确定该调用哪个技能的情况。

## 2. 论文任务编排

路径：`plugins/academic-paper-one-stop-plugin/skills/academic-paper-router/`

将复杂任务拆成可执行阶段，规定 Writer、Translator、Editor 和 Auditor 的先后顺序，并在阶段间传递事实锁、术语表和作者查询。

## 3. 科学论文撰写

路径：`plugins/academic-paper-one-stop-plugin/skills/academic-paper-writer/`

根据研究事实撰写、续写或重构 Introduction、Methods、Results、Discussion/Conclusion、Abstract 和 Title。

## 4. 学术英语润色

路径：`plugins/academic-paper-one-stop-plugin/skills/academic-paper-editor/`

提供 Level 1 校对、Level 2 语言润色和 Level 3 深度编辑。修改顺序是结构、段落、主张证据、句法、词汇和一致性。

## 5. 学术论文翻译

路径：`plugins/academic-paper-one-stop-plugin/skills/academic-paper-translator/`

中英双向翻译。先锁定术语和主张强度，再按目标语言的论文功能重构，最后执行双向回查。

## 6. 投稿前审查

路径：`plugins/academic-paper-one-stop-plugin/skills/academic-paper-auditor/`

默认只诊断，不重写。按 Critical、Major、Minor 和 Suggestion 检查结构、证据、语言、图表、引文及跨节一致性。

## 7. 学术论文大保健

路径：`plugins/academic-paper-one-stop-plugin/skills/academic-paper-all-in-one/`

All-in-One 单技能兼容版。适用于只能加载一个 Skill 的环境。功能覆盖写作、翻译、润色和审查，但模块化程度低于“学术论文一条龙”。

## 选择原则

- 正式、长期、整篇论文：优先 **学术论文一条龙**；
- 任务很明确：可直接调用对应专业模块；
- 平台只允许一个技能：使用 **学术论文大保健**；
- 同时安装模块化版和单技能版不会增加能力，可能造成入口重复。
