# qzz-skills

[![GitHub stars](https://img.shields.io/github/stars/qinzhaizhai/qzz-skills?style=flat-square&logo=github)](https://github.com/qinzhaizhai/qzz-skills/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/qinzhaizhai/qzz-skills?style=flat-square&logo=github)](https://github.com/qinzhaizhai/qzz-skills/network/members)
[![GitHub issues](https://img.shields.io/github/issues/qinzhaizhai/qzz-skills?style=flat-square&logo=github)](https://github.com/qinzhaizhai/qzz-skills/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/qinzhaizhai/qzz-skills?style=flat-square&logo=github)](https://github.com/qinzhaizhai/qzz-skills/commits/main)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg?style=flat-square)](https://creativecommons.org/licenses/by-nc/4.0/)

## qzz-skills 是什么

Skill 是一套写给 Agent 的做事方法，遵循 [agentskills.io](https://agentskills.io/specification) 开放标准。安装到支持 Skills 的 Agent（如 Claude Code、Codex、Gemini 等）后，可以在对话里直接调用。

装好 `qzz-c-exam` 或 `qzz-python-exam` 后，你可以让 Agent：

- 根据剩余天数和基础，把 C 语言 / Python 期末复习拆成按天推进的冲刺计划
- 用 80/20 划出必考重点，先练最稳拿分的题
- 按单选 / 多选 / 判断 / 填空 / 读程序写输出 / 改错 / 简答 / 编程模板微模块带练，一次一题不给暗示
- 按五维错因（概念混淆 / 语法与边界 / 追踪失误 / 审题遗漏 / 模板不熟）批改错题并出变式复测
- 复习结束时生成可打印的 Markdown 错题表、“考前 30 分钟警报”与跨会话断点续学进度块

## 第 1 步：安装

### 方式一：一句话让 Agent 帮你装

直接把下面这句话发给支持执行命令的 Agent（如 Claude Code、Codex）：

```text
请帮我安装 https://github.com/qinzhaizhai/qzz-skills 中的 qzz-c-exam 技能
```

安装 Python 技能时，把上面句子中的 `qzz-c-exam` 换成 `qzz-python-exam` 即可。

### 方式二：通用命令（Claude Code / Codex）

```bash
npx -y skills add qinzhaizhai/qzz-skills
```

### 方式三：手动导入

手动导入分两种场景：

- 支持文件夹导入的 Agent：将仓库中的 `skills/qzz-c-exam/` 或 `skills/qzz-python-exam/` 整个目录复制到对应工具的 `skills` 目录。
- 支持压缩包上传的平台（如 WorkBuddy）：上传顶层为 `qzz-c-exam/` 的 `qzz-c-exam.zip`，或顶层为 `qzz-python-exam/` 的 `qzz-python-exam.zip`，可通过以下任一方式获取：
  - 直接从 GitHub Release 附件下载对应 zip（`qzz-c-exam.zip` / `qzz-python-exam.zip`）
  - 从 GitHub Actions 的 Artifact（`qzz-c-exam-dist` / `qzz-python-exam-dist`，推送 `v*` 标签或手动触发 CI 时生成）下载并解压，得到内层的 `qzz-c-exam.zip` / `qzz-python-exam.zip`
  - 本地在仓库根目录运行 `python3 scripts/package.py qzz-c-exam` 或 `python3 scripts/package.py qzz-python-exam`（需 Python 3.9+，Windows 可用 `python` / `py -3`），产物位于 `dist/qzz-c-exam.zip` / `dist/qzz-python-exam.zip`；或直接手动压缩对应 `skills/<技能名>/` 目录（压缩包顶层需保留 `qzz-c-exam/` 或 `qzz-python-exam/` 目录）

## 第 2 步：开始使用

直接在对话里说清楚你要复习的科目、剩余天数和当前情况。

```text
我还有 3 天考 C 语言期末，零基础，每天能学 4 小时，主要考选择、读程序写结果和简单编程题。帮我制定冲刺计划并开始带我过第一部分。
```

```text
我还有 3 天考 Python 期末，零基础，每天能学 4 小时，主要考选择、读程序和简单编程题。帮我制定冲刺计划并开始带我过第一部分。
```

```text
先出一道关于指针与数组退化的读程序题考我，再按五维错因批改。
```

```text
先出一道关于切片负步长的读程序题考我，再按五维错因批改。
```

```text
还有 30 分钟进考场，别向我提问，根据刚才这轮错题直接给我考前 30 分钟警报。
```

```text
保存进度。
```

复习过程中随时可以说：`看进度` / `难一点` / `简单点` / `直接给答案` / `导出错题表` / `保存进度`；新对话粘贴保存的状态块并说 `从这里继续` 即可恢复。

## 第 3 步：在同一个对话里继续

不需要反复重发指令。在同一轮对话里直接回答 Agent 出的题、贴上你的代码或手算步骤，它会接着：

1. 批改当前作答并定位主错因
2. 答错时补一道针对同一个坑点的变式复测题
3. 记住本次对话里实际做错的薄弱点，用于最后的错题表、考前警报和断点续学块

## 目前包含的技能

| 技能 | 用途 | 状态 |
| :--- | :--- | :--- |
| `qzz-c-exam` | 高校大一 C 语言期末突击与刷题教练（含考点与母题库） | 已收录 27 个考点、107 道母题 |
| `qzz-python-exam` | 高校大一 Python 期末突击与刷题教练（含考点与母题库） | 已收录 24 个考点、88 道母题 |

## 帮助

- 问题反馈与勘误：[GitHub Issues](https://github.com/qinzhaizhai/qzz-skills/issues)
- 作者：@秦翟翟 · [小红书](https://xhslink.com/o/4ro52j1sMvY)

## 许可证

采用 [CC BY-NC 4.0](./LICENSE)（署名-非商业性使用 4.0）许可发布。

- 允许个人学习、研究及非商业分享与改编（需保留署名、注明修改并附许可链接）。
- 未经授权不得用于商业用途，包括但不限于直接售卖、整合进付费课程/题库产品或与付费服务捆绑。
- 如需商业授权，请通过 [GitHub Issues](https://github.com/qinzhaizhai/qzz-skills/issues) 或[小红书](https://xhslink.com/o/4ro52j1sMvY)联系。
