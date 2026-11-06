# Savenow · 换一个 AI，接着做

**把项目的目标、进展、决定和依据留在项目里，让下一次会话有地方接手。**

适合已经持续了一段时间、需要跨天或跨会话推进的工程。只有一个简单问题时，直接处理即可。

你提供现有文件、已确认的决定和当前任务。Savenow 保留原件，建立一个短入口，把当前状态、长期决定和完整历史分开。以后换一个 AI，先读当前；需要查原因时，再沿索引找到原始记录。

## 开始使用

把下面这段话交给支持 Skill 的 AI 工具：

```text
帮我安装 savenow：
https://github.com/DYLANFREE/jun-skills/tree/main/skills/savenow

只安装这个完整文件夹。已有同名版本时先比较，保留我的自定义，不直接覆盖。
```

在要保存的项目根目录里说：

```text
用 savenow 保存这个项目。根据现有资料记录目标、真实进展、关键决定和下一步。
保留原件和未解决的分歧。这次只整理连续记忆。
```

换到新会话后，可以直接说：

```text
接手这个工程，先告诉我现在做到哪里，以及还有什么需要我决定。先只读。
```

如果工具没有自动读取项目入口，明确让它先读根目录的 `SAVENOW.md`。支持 `$savenow` 的工具也可以使用该调用方式。安装本方法不会创建云端记忆服务，也不会自动同步不同电脑；接手者需要能读取同一份项目文件。

## 怎样接上

![Savenow 保存与恢复流程](docs/workflow.svg)

[下载交互图](docs/workflow.html) · [图源](docs/workflow.json)。GitHub 文件页不运行 HTML；下载后用浏览器打开。图展示保存、项目文件和恢复的关系，具体规则以 [SKILL.md](SKILL.md) 为准。

| 位置 | 保存什么 |
|---|---|
| `SAVENOW.md` | 唯一恢复入口与阅读顺序 |
| `AGENTS.md` / `CLAUDE.md` | 让相应工具找到入口；保留项目原有规则 |
| `_savenow/PROJECT.md` | 长期目标、角色、架构和边界 |
| `_savenow/CHECKPOINT.md` | 当前进展、各条工作线和下一步条件 |
| `_savenow/MEMORY.md` | 重要决定与可复用经验 |
| `_savenow/INDEX.md` | 依据、旧文件和关键词的去向 |
| `_savenow/GUIDE.md` | 没有安装本 Skill 的 AI 也能照着维护的指南 |
| `_savenow/CHANGELOG.md`、`handoffs/`、`history/` | 近期变化、详细交接与完整历史 |

## 看一次实际演练

[苔庭活动牌：从五份散落笔记到新 AI 接手](examples/first-save/README.md)包含虚构输入、实际生成的项目文件、恢复答复和复现步骤。

项目材料是合成的，保存和接手操作是真实执行的。它展示了这一次发生什么，不代表所有模型、客户端或长期使用都已验证。

## 使用边界

- 保存只维护连续记忆，不执行旧待办，不授权改业务、部署或外部操作。
- 有实质矛盾时，保留双方来源与未决事项，不替负责人编一个结论。
- 普通保存只处理本次断点替代的记录。全工程历史整理必须另行明确要求；项目内 `GUIDE.md` 已包含这种整理方法，称为 `restme`。保存和恢复不依赖另装 Restme Skill。
- 文件会留在项目目录。自己向公开仓库提交前，要按内容确定可公开范围；不要把密钥、私人对话或旧许可混进记忆。
- 需要能读写本地项目的 AI。脚本使用 Python 3.10+ 标准库，无需 API key、数据库或后台服务。模板以中文和北京时间标签为默认，可按项目实际时区填入并保持一致。

启动文件是否自动加载取决于宿主工具，见 [OpenAI 项目指令](https://learn.chatgpt.com/docs/agent-configuration/agents-md)、[Cursor Rules](https://cursor.com/docs/rules)和 [Claude Code Memory](https://code.claude.com/docs/en/memory)。这些文档说明入口机制，不替代实际接手验证。

## 检查与反馈

在本 Skill 文件夹里运行：

```sh
python3 scripts/inventory_continuity.py /path/to/project
python3 scripts/validate_savenow.py /path/to/project
python3 -m unittest discover -s tests -v
```

盘点只提供候选文件。校验器检查约定的结构、索引路径、状态和编号；通过不代表内容准确，也不代表 AI 已理解或用户已验收。模板中的占位符需要填写后才能检查项目，不能把空白模板当作完成示例。

反馈请提交到 [Jun Skills Issues](https://github.com/DYLANFREE/jun-skills/issues)，说明当时要保存什么、接手时遗漏或误解了什么，并先去掉私人内容。

## 版本与许可

公开包版本 `0.1.0.0`，记忆结构版本 `3`。两者含义不同。

主体方法、脚本和模板采用 [MIT](LICENSE)。图件由 Archify 生成，其随附查看器使用 [Archify MIT 许可](docs/ARCHIFY-LICENSE)。Archify 仅用于制作说明图，不是运行 Savenow 的依赖。

本次公开包装保留方法正文；将私有项目举例改为通用示例，移除不能随包复核的私人历史验证声明，使 Claude 模板的导入语句符合当前文档，并补齐当前交接的路径与工作线关联校验。私人工程、旧聊天与全局安装未随包公开。
