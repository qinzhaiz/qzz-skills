# Contributing

欢迎补充考点、改进 `SKILL.md` 工作流、或提交清洗后的 `.json` 母题。

## 新增或修改题目

1. **保持数据格式**：Skill 内 `assets/` 统一只放 `.json` 文件（避免部分平台不支持 `.jsonl`）。
2. **外键一致**：每道母题（`atoms-*.json`）的 `topic` 字段必须对应 `topics-*.json` 中已存在的 `topic_id`。
3. **合规与版权**：不要直接提交受版权保护的高校原卷、PDF 或 AGPL-3.0 题库原文。提炼考点结构后，请改写题干措辞、变量名与数值。
4. **实测验算**：
   - C 语言读程序/改错/编程题须经本地编译器核对输出，剔除未定义行为（UB）争议题。
   - Python 读程序/改错/编程题须在 Python 3.9+ 实跑核对输出（注意显式 `encoding="utf-8"`、随机数固定种子、集合不依赖输出顺序），剔除字符串驻留、`is` 比较字符串、`id()` 复用等依赖版本或实现细节的争议题。

## 提交前本地校验

在仓库根目录执行（需 Python 3.9+；Windows 可用 `python` 或 `py -3` 替代 `python3`）：

```bash
python3 scripts/validate_c.py
python3 scripts/validate_python.py
```

如需单独打包某一个 Skill 用于本地或平台导入：

```bash
python3 scripts/package.py qzz-c-exam
python3 scripts/package.py qzz-python-exam
```

修改 `SKILL.md` 的 `description`、工作流或 `references/*.md` 后，请按对应的 `tests/qzz_c_exam_evals.md` / `tests/qzz_python_exam_evals.md` 抽测或全量回归，并把结果补记到 `tests/reports/` 报告中。
