# Changelog

All notable changes to `qzz-skills` will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.4.0] - 2026-12-25

### Added
- 新增独立技能 `qzz-python-exam`（`skills/qzz-python-exam/`）：收录 24 个考点（16 高频 + 8 中频）与 88 道母题（16 个高频考点各 4 题、8 个中频考点各 3 题，共 64 + 24 道；覆盖 8 种题型、`code_trace` 34 题），并附 `assets/topics-python.json` 与 `assets/atoms-python.json`。
- 新增 `scripts/validate_python.py`，对 Python 技能 frontmatter 与两份资产执行与 C 同级的严格校验（含 `recommended_types` 双向一致、`frequency` 与 `subject` 对齐）。
- 新增 `tests/qzz_python_exam_evals.md`（15 条回归用例 T01–T15）与 `tests/reports/qzz_python_exam_evals_report_2026-12-25.md`。

### Changed
- `qzz-python-exam` 的 `SKILL.md` 与 `references/` 对齐 `qzz-c-exam` 增强版并升级至 `v0.2.0`：补计分口径、徽章门槛、`从这里继续` 指令、完整断点续学状态块（`version: 1`/`plan`/`stats`/`wrong_questions`/`good`）、错题表与考前 30 分钟警报规则、按题型自检门禁，以及覆盖 24 个考点的高频 Gotchas 与 `short_answer` 踩分口径。
- `README.md`、`CONTRIBUTING.md`、`docs/schema.md` 更新为多技能说明：安装与使用示例、校验/打包命令、Python 3.9+ 实跑口径、双 Artifact 与双发布产物。
- 两个技能的 `SKILL.md` §1 新增“未指明科目时先确认”规则：用户只说“期末冲刺 / 刷题”而未指明课程时先问要复习哪一门（如 C 语言还是 Python），多技能同时安装时不默认开考。
- CI（`.github/workflows/ci.yml`）：`validate` 在 Python 3.9 / 3.12 矩阵下校验并打包两个技能（`package.py` 全局执行所有 `validate_*.py`）；`release` 同时上传 `qzz-c-exam-dist` / `qzz-python-exam-dist`，标签发布附带 `dist/qzz-c-exam.zip` 与 `dist/qzz-python-exam.zip`。

### Fixed
- 根据 `qzz-python-exam` 首轮验收测试暴露的问题：`quiz-rules.md` 输出前自检门禁新增“选择题必须先把正确结果完整算出并与 A–D 逐项比对（负步长切片/负数整除等先逐步推导），禁止先写选项再倒推”；`SKILL.md` §1 将模糊意图路由升级为硬门禁（用户只说“有点迷/没搞懂/容易混”时先只问一句，未回复前不讲解、不摸底、不出题）。

## [0.3.0] - 2026-12-24

### Added
- 新增 4 个考点：`c-storage-class`（存储类别与生命周期，高频）、`c-pointer-advanced`（指针进阶）、`c-string-input`（字符与字符串输入）、`c-struct-advanced`（结构体进阶：嵌套、对齐与链表基础）。
- 新增 22 道母题（总计 27 个考点、107 道母题）：为 `c-file-io`、`c-bitwise-operators`、`c-array-algorithms` 各补 2 题，为 `c-preprocessor-macro`、`c-string-library` 各补 1 题，并覆盖 4 个新考点。
- 新增 `tests/qzz_c_exam_evals.md` 与验收测试报告（15 条回归用例，覆盖触发边界、模式路由、单题门禁、错题变式与断点续学）。

### Changed
- `scripts/validate_c.py` 对 `recommended_types` 改为全考点双向严格校验，并补充母题与所属考点 `frequency`、`subject`、字段类型、`core_rules` 长度等校验；`scripts/package.py` 增加 Skill 名称与路径防护。
- 统一 `SKILL.md` 与 `sprint-templates.md` 的掌握度徽章门槛与计分口径，断点续学状态块新增 `good`（🟩）、逐考点统计与错题摘要；`SKILL.md` 明确“从这里继续”、空状态、模式阈值与逐题摸底规则。
- `quiz-rules.md` 新增按题型区分的输出前自检门禁；`c-rules.md` 增加 `short_answer` 踩分口径与位运算/typedef 等 Gotchas；README 更新安装方式、快捷指令与许可证表述。
- CI 校验阶段增加 `scripts/package.py` 打包冒烟测试；README 补充 Artifact 触发条件与本地打包说明。

### Fixed
- 修正 `c_file_io_002` 题干缺失代码、`c_file_io_005` 题干泄露文件字节数、`c_preprocessor_003` 解析示例缺少不安全宏前提、`c_struct_004` 头文件/作用域前提、`c_bitwise-operators` 负数左移 UB 与补码表述。
- 放宽 `c_loops_004`、`c_array_algo_003`、`c_struct_003`、`c_file_io_005`、`c_dynamic_memory_003` 等过严的评分点，并修正相关题干与解析。
- 同步扩充后考点规则：`c-file-io`（fseek/ftell/二进制模式）、`c-string-library`（strchr/strstr/strncpy）、`c-preprocessor-macro`（条件编译）、`c-bitwise-operators`（取反掩码）、`c-storage-class`（块作用域遮蔽）等。
- 补齐 12 个考点的 `recommended_types` 漏项。
- 修正 `c_preprocessor_003` 括号反例、`c_struct_004` 题干限定、`c_loops_003` 题干与错误修法、`c_ptr_basics_004` 题干泄题、`c_data_types_004` 补码前提等题目问题。
- 修正 `c-io-format` 的 scanf 空白语义、`c-loop-trace` 的 break 陷阱、`c-data-types` 有符号越界转换、`c-operators` 优先级与未排序副作用、`c-recursion` 实参求值、`c-string-basics` 容量口径、`c-bitwise-operators` 移位规则、`c-typedef-enum-union` 对齐大小、`c-preprocessor-macro` 头文件搜索顺序等考点表述。
- 修正 `c_file_io_002` / `c_ptr_array_004` 的未定义行为表述、`c_array_algo_002` 踩分点、`c_2d_array_002` 形参写法、`c_dynamic_memory_001` 选项与踩分点一致性等评分口径。

## [0.2.0] - 2026-12-23

### Added
- `[qzz-c-exam]` 导入完整 C 语言题库：`assets/topics-c.json`（23 个考点：16 高频 + 7 中频）与 `assets/atoms-c.json`（85 道母题，覆盖 8 种题型，`code_trace` 占比 30.6%）。

### Changed
- 将校验脚本移至仓库根 `scripts/validate_c.py`，`skills/qzz-c-exam/` 只保留运行时文件（`SKILL.md`、`references/`、`assets/`）；同步更新 CI、`scripts/package.py` 与文档中的路径。

### Fixed
- 修正 `c_ident_const_002`（明确 `sizeof('K') == sizeof(int)`）、`c_2d_array_003`（消除 0/1 起始下标歧义）、`c-dynamic-memory` 强转表述、`c_operators_004` 错别字与 `c_file_io_003` 标点。
- 对齐 `c-operators`、`c-io-format`、`c-loops`、`c-loop-trace` 的 `recommended_types` 与实际母题覆盖题型。

## [0.1.0] - 2026-12-23

### Added
- 初始化 `qzz-skills` 多技能仓库结构（遵循 `agentskills.io` 开放标准）。
- 新增独立自包含技能 `skills/qzz-c-exam/`（`SKILL.md`、`references/`、`assets/`、`scripts/validate_c.py`）。
- 提供 `assets/topics-c.json` 与 `assets/atoms-c.json` 双文件结构模板（各含 2 条示例条目，供后续清洗扩充）。
- 新增仓库维护工具 `scripts/package.py` 与 GitHub Actions 自动校验配置 `.github/workflows/validate.yml`。
- 新增 `docs/schema.md`（统一字段规范）。
