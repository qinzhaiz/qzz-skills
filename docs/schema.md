# 数据 Schema 规范（跨科目复用）

所有科目 Skill（当前为 `qzz-c-exam` 与 `qzz-python-exam`，后续可扩展 数据结构 / 计算机网络）统一在各自的 `assets/` 目录下维护两个 `.json` 文件，通过 `topic_id` 一对多关联。

## 1. `assets/topics-<track>.json`（知识点骨架）

| 字段 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `topic_id` | string | 是 | 全局唯一标识，建议 `<track>-<slug>`（如 `c-pointer-array`、`py-mutable-copy`） |
| `subject` | string | 是 | 科目名（`c` / `python` / `algorithms-ds` / `computer-networks`） |
| `name` | string | 是 | 知识点中文名 |
| `frequency` | string | 是 | `high` / `medium` / `low` |
| `core_rules` | string[] | 是 | 2–4 条核心规则与判定口诀 |
| `classic_traps` | string[] | 是 | 高频踩坑点 |
| `recommended_types` | string[] | 是 | 该考点常考题型，须与该考点母题实际覆盖的题型集合保持一致（供校验脚本双向检查） |

## 2. `assets/atoms-<track>.json`（母题库）

| 字段 | 类型 | 必填 | 说明 |
| :--- | :--- | :--- | :--- |
| `id` | string | 是 | 题目唯一 ID（如 `c_ptr_basics_001`、`py_mutable_copy_001`） |
| `subject` | string | 是 | 科目名 |
| `topic` | string | 是 | 外键，必须命中 `topics-<track>.json` 的 `topic_id` |
| `frequency` | string | 是 | `high` / `medium` / `low` |
| `type` | string | 是 | 题型枚举（见下） |
| `stem` | string | 是 | 题干 |
| `answer_steps` | string | 是 | 分步推导与标准答案 |
| `common_mistake` | string | 是 | 常见错法 |
| `score_points` | string[] | 是 | 踩分点列表 |

### 允许的题型枚举

`single_choice`、`multi_choice`、`true_false`、`blank_fill`、`matching`、`code_trace`、`debug`、`hand_trace`、`calculation`、`short_answer`、`coding_template`。

当前 C 题库（107 题）与 Python 题库（88 题）实际都使用 8 种题型（`single_choice`、`multi_choice`、`true_false`、`blank_fill`、`code_trace`、`debug`、`short_answer`、`coding_template`）；其中 Python 题库分布为 `single_choice` 22、`code_trace` 34、`blank_fill` 11、`true_false` 6、`coding_template` 6、`debug` 5、`short_answer` 2、`multi_choice` 2。`matching`、`hand_trace`、`calculation` 为预留枚举，后续使用前需在 `c-rules.md` / `python-rules.md` 补充对应踩分口径。

## 3. 校验规则

- `topic_id` 与母题 `id` 分别在对应文件内全局唯一。
- 母题 `topic` 必须命中 `topics-<track>.json` 中已定义的 `topic_id`。
- 母题 `frequency` 必须与所属考点的 `frequency` 一致。
- 考点的 `recommended_types` 须与该考点母题实际覆盖的题型集合双向一致；未声明或多出题型时校验失败。
- 本地校验命令：在仓库根目录运行 `python3 scripts/validate_c.py` 与 `python3 scripts/validate_python.py`（Python 3.9+；Windows 可用 `python` / `py -3`）。
- CI（`.github/workflows/ci.yml`）：push / PR 到 `main` 自动在 Python 3.9 与 3.12 下校验两个技能并执行 `scripts/package.py` 打包冒烟测试；推送 `v*` 标签或手动触发时分别上传 `qzz-c-exam-dist`（`dist/qzz-c-exam.zip`）与 `qzz-python-exam-dist`（`dist/qzz-python-exam.zip`）Artifact，标签触发会发布同时包含两个 zip 的 GitHub Release。
