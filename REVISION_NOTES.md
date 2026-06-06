# v2.2.0 修订说明

## 1. 名称调整

| v2.1.0 名称 | v2.2.0 名称 | 说明 |
|---|---|---|
| 学术论文大宝 | **学术论文一条龙** | 作为模块化合集、插件和总入口的统一中文名称 |
| 学术论文大宝·单技能版 | **学术论文大保健** | 作为 All-in-One 单技能兼容版的中文名称 |
| `academic-paper-master-skill-cn` | `academic-paper-one-stop-skill-cn` | Git 仓库建议目录名 |
| `academic-paper-master-plugin` | `academic-paper-one-stop-plugin` | 插件内部 ASCII 标识 |
| `academic-paper-master-skill` | `academic-paper-one-stop` | 总入口技能内部 ASCII 标识 |

其他模块内部标识保持不变，以减少迁移成本。

## 2. Codex 显示方式

每个技能的 `agents/openai.yaml` 已更新：

- 总入口显示为 **学术论文一条龙**；
- 单技能版显示为 **学术论文大保健**；
- 插件市场和插件详情页显示为 **学术论文一条龙**。

内部标识仍必须遵守 Agent Skills 的 ASCII 命名规则。Codex 技能选择器显示中文名称，底层目录和显式标识使用英文。

## 3. 使用文档重写

本次修订新增或重写：

- `README.md`：增加三层工作原理、两种发行形态、典型场景、边界和仓库导航；
- `docs/SKILL_OVERVIEW.md`：新增完整技能全景介绍；
- `docs/WORKFLOW.md`：新增从任务诊断到投稿审查的十阶段流程；
- `QUICKSTART.md`：增加选择技能、输入模板和常见流程；
- 各模块 `USAGE.md`：补充适用场景、不适用场景、输入、步骤、输出、质量回查和调用示例；
- `CODEX_INSTALL.md` 与 `GITHUB_UPLOAD.md`：更新新名称、目录和版本；
- `CHANGELOG.md`：记录版本迁移。

## 4. 功能没有被削弱

名称调整不改变原有核心方法：

```text
目标论文观察 → 句子功能标注 → 分节建模 → 语法/词汇提取
→ 撰写/翻译/润色 → 真实论文验证 → 事实与主张强度回查
```

Writer、Editor、Translator、Auditor 和 Router 仍然共享事实锁、术语锁、主张强度、作者查询和目标期刊约束。

## 5. 从 v2.1.0 迁移

若以前安装了旧版，建议先删除旧目录，再复制 v2.2.0 的全部技能，避免 Codex 同时显示旧名称和新名称。

macOS/Linux：

```bash
rm -rf ~/.agents/skills/academic-paper-master-skill
rm -rf ~/.agents/skills/academic-paper-one-stop
rm -rf ~/.agents/skills/academic-paper-all-in-one
cp -R plugins/academic-paper-one-stop-plugin/skills/* ~/.agents/skills/
```

Windows PowerShell：

```powershell
Remove-Item -Recurse -Force "$HOME\.agents\skills\academic-paper-master-skill" -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force "$HOME\.agents\skills\academic-paper-one-stop" -ErrorAction SilentlyContinue
Remove-Item -Recurse -Force "$HOME\.agents\skills\academic-paper-all-in-one" -ErrorAction SilentlyContinue
Copy-Item -Recurse -Force "plugins\academic-paper-one-stop-plugin\skills\*" "$HOME\.agents\skills\"
```

重新启动 Codex 后，在技能列表中确认显示新名称。
