# Codex 安装说明

## 1. 中文名称与内部标识

安装后，Codex 中显示：

- **学术论文一条龙**：模块化总入口；
- **学术论文大保健**：All-in-One 单技能版；
- 以及论文任务编排、科学论文撰写、学术英语润色、学术论文翻译和投稿前审查。

Agent Skills 的 `name` 与目录名必须使用 ASCII 小写字母、数字和连字符。中文名称由每个技能的 `agents/openai.yaml` 中 `interface.display_name` 提供。因此，界面显示中文，底层目录仍为英文。

## 2. 推荐安装：作为仓库插件

1. 克隆或解压本仓库；
2. 在 Codex 中打开仓库根目录 `academic-paper-one-stop-skill-cn`；
3. 仓库内的 `.agents/plugins/marketplace.json` 会指向 `plugins/academic-paper-one-stop-plugin`；
4. 重启 Codex；
5. 打开 Plugins，找到 **学术论文一条龙** 并启用；
6. 在对话中输入 `$` 或打开技能列表，选择中文技能。

## 3. 安装到个人技能目录

### macOS / Linux

在仓库根目录执行：

```bash
bash scripts/install_user_skills.sh
```

或者手动复制：

```bash
mkdir -p ~/.agents/skills
cp -R plugins/academic-paper-one-stop-plugin/skills/* ~/.agents/skills/
```

### Windows PowerShell

```powershell
powershell -ExecutionPolicy Bypass -File scripts\install_user_skills.ps1
```

或者手动复制：

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
Copy-Item -Recurse -Force "plugins\academic-paper-one-stop-plugin\skills\*" "$HOME\.agents\skills\"
```

复制后重启 Codex。

## 4. 只安装单技能版

平台只能安装一个 Skill 时，只复制：

```text
plugins/academic-paper-one-stop-plugin/skills/academic-paper-all-in-one/
```

安装后显示为 **学术论文大保健**。

## 5. 从 GitHub 安装

上传仓库后，可在 Codex 中使用技能安装器并指定目录：

```text
请从 <GitHub 仓库地址> 的
plugins/academic-paper-one-stop-plugin/skills
安装全部技能。
```

只安装单技能版时指定：

```text
plugins/academic-paper-one-stop-plugin/skills/academic-paper-all-in-one
```

## 6. 安装后验证

在仓库根目录运行：

```bash
python scripts/validate_repo.py
```

然后重启 Codex，确认技能列表中出现 **学术论文一条龙** 和其他中文模块。
