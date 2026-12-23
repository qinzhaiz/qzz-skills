# qzz-skills

[![GitHub stars](https://img.shields.io/github/stars/qinzhaiz/qzz-skills?style=flat-square&logo=github)](https://github.com/qinzhaiz/qzz-skills/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/qinzhaiz/qzz-skills?style=flat-square&logo=github)](https://github.com/qinzhaiz/qzz-skills/network/members)
[![GitHub issues](https://img.shields.io/github/issues/qinzhaiz/qzz-skills?style=flat-square)](https://github.com/qinzhaiz/qzz-skills/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/qinzhaiz/qzz-skills?style=flat-square)](https://github.com/qinzhaiz/qzz-skills/commits/main)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg?style=flat-square)](https://creativecommons.org/licenses/by-nc/4.0/)

## qzz-skills 是什么

Skill 是一套写给 Agent 的做事方法，遵循 [agentskills.io](https://agentskills.io/specification) 开放标准。安装到支持 Skills 的 Agent（如 Claude Code、Codex、Gemini 等）后，可以在对话里直接调用。

装好 `qzz-c-exam` 后，你可以让 Agent：

- 根据剩余天数和基础，把 C 语言期末复习拆成按天推进的冲刺计划
- 用 80/20 划出必考重点，先练最稳拿分的题
- 按单选 / 判断 / 填空 / 读程序写输出 / 改错 / 编程模板微模块带练，一次一题不给暗示
- 按五维错因（概念混淆 / 语法与边界 / 追踪失误 / 审题遗漏 / 模板不熟）批改错题并出变式复测
- 复习结束时生成可打印的 Markdown 错题表、“考前 30 分钟警报”与跨会话断点续学进度块

## 第 1 步：安装

### 方式一：通用命令（Claude Code / Codex）

```bash
npx -y skills add qinzhaiz/qzz-skills
```

### 方式二：手动导入

下载仓库 ZIP 或 Release 包并解压：

- 支持文件夹导入的 Agent：将 `skills/qzz-c-exam/` 整个目录复制到对应工具的 `skills` 目录。
- 支持压缩包上传的平台：从 GitHub Release 附件或 GitHub Actions 构建产物（Artifact）下载 `qzz-c-exam.zip`，或本地运行 `python3 scripts/package.py qzz-c-exam` 生成后上传（或直接手动压缩 `skills/qzz-c-exam/`）。

## 第 2 步：开始使用

直接在对话里说清楚你要复习的科目、剩余天数和当前情况。

```text
我还有 3 天考 C 语言期末，零基础，每天能学 4 小时，主要考选择、读程序写结果和简单编程题。帮我制定冲刺计划并开始带我过第一部分。
```

```text
直接出几道指针与数组退化、宏定义和 static 的读程序题考我，按五维错因批改。
```

```text
还有 30 分钟进考场，别向我提问，根据刚才这轮错题直接给我考前 30 分钟警报。
```

```text
保存进度。
```

## 第 3 步：在同一个对话里继续

不需要反复重发指令。在同一轮对话里直接回答 Agent 出的题、贴上你的代码或手算步骤，它会接着：

1. 批改当前作答并定位主错因
2. 补一道针对同一个坑点的变式复测题
3. 记住本次对话里实际做错的薄弱点，用于最后的错题表、考前警报和断点续学块

## 目前包含的技能

| 技能 | 用途 | 状态 |
| :--- | :--- | :--- |
| `qzz-c-exam` | 高校大一 C 语言期末突击与刷题教练（含 `topics-c.json` / `atoms-c.json` 模板） | 已收录 27 个考点、107 道母题 |

## 许可证

采用 CC BY-NC 4.0（署名-非商业性使用 4.0），个人学习与自用免费；商业使用请联系作者授权。
