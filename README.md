# AlgorithmTextsEdit

算法手册的 Markdown 化、题解板子沉淀与 Word 重新排版项目。

本页记录当前进度；阶段设计和原验收口径见[算法手册重构计划](算法手册重构计划.md)。

## 当前状态

- **P0 基线已完成**：已归档 1 份 Word 和 4 份 PDF，记录 SHA256，配置项目内 Python 环境和便携 Pandoc。见[基线](sources/baseline.md)和 [P0 执行记录](reports/P0-执行记录.md)。
- **P1 Word → Markdown 及人工修订已完成**：历史修订见 [P1 修订记录](reports/P1-修订记录.md)。经 P3 整理后，[正式手册](docs/index.md)现有 7 个 Part、45 个编号小节和 2 个前置章节。
- **P2 题解 → 候选板子已完成**：盘点 136 篇题解，整理出 45 个候选，其中 21 个强烈推荐。见[候选看板](staging/INDEX.md)、[首轮短名单](staging/SHORTLIST.md)和[候选审计](reports/snippet-audit.md)。
- **P3 进行中**：已按学习路线整理 Part 7 并按前六 Part 的写法修订板子。两份博弈候选初筛均不采用原片段，保留参考；其余 43 个候选待筛选。`tools/review.py`、`tools/merge.py` 尚未实现，尚无候选合并 dry-run。
- **P4 Word / PDF 构建待实现**：`tools/build_docx.py`、`assets/reference.docx` 和正式构建产物均未就绪，尚未进行排版和 PDF 目检。
- **P5 PDF 附录可选**：原件已归档，尚未转成附录候选；不阻塞 P3/P4。

### P3 · Part 7 博弈论

已依据[学习路线](docs/part7-博弈论/博弈论学习路线.md)把五阶段编为 7.1–7.5：必胜 / 必败态与 Bash、Nim / Anti-Nim、威佐夫、Fibonacci Nim、SG / mex 与独立子游戏。Part 5 旧条目已移出，正式索引、顺序和映射已校齐。Part 7 板子统一接入 1.1 默认模板；本地验证见 [Part 7 整理记录](reports/p3-part7-review.md)。P3 全部完成后，Part 7 随其余章节进入[统一评审](reports/p3-part7-review.md#p3-完成后的统一评审)。

## Part 7 整理前的复验

复验基于 `main` 的 `32b9c01`。会写输出的脚本在隔离副本中运行。

- **环境与原件**：`tools/verify_env.py` 通过（Python 3.14.0、Pandoc 3.14、g++ 14.2.0），5 份原件的 SHA256 均与基线一致。
- **P1 原 Word 初转稿**：`tools/docx2md.py` 重建 6 个 Part、41 节、70 个代码块、3647 行源代码、332 个公式、127 条 Callout；`tools/verify.py` 对照为 **0 问题**，与[初转审计](reports/convert-audit.md)一致。用该脚本对照 `32b9c01` 的 42 节修订稿报告 **347 项差异**，包含人工改动和两条当时尚未修复的目录死链；该脚本用于核对初转稿与原 Word 的一致性。
- **P1 修订稿代码（`32b9c01`）**：`tools/audit_code.py` 找到 **78 个代码块**，按脚本口径识别的 **15 个完整程序均通过 C++17 语法检查**；63 个片段中 14 个需要上下文。[更早的代码审计](reports/code-audit.md)记录了 76 个代码块、19 个完整程序通过。
- **P2 候选**：`tools/inventory.py` 复核 136 篇、75 个标签、142 个代码块、14962 行代码；`tools/make_batches.py` 重建的 8 份批次清单与仓库一致。`tools/qa_snippets.py --rebuild` 得到 **45 个候选、0 重复、0 校验问题**；45 个 `compile: pass` 来自候选的历史记录，本次 QA 未重新编译候选。

同轮清理了 204 个可重建的本地测试二进制、代码摘录和 Python 缓存（约 9.81 MiB），清理未改动 Git 跟踪文件。

## 目录

```text
sources/    只读原件（docx、pdf、基线哈希）
docs/       正式版 Markdown，唯一真源
staging/    候选板子（inbox / snippets / appendix）
tools/      转换、验证、题解盘点和候选 QA 脚本
assets/     标签与章节映射；Word 样式模板待建
build/      预留的 docx / pdf 输出目录（生成文件由 Git 忽略）
reports/    基线执行、转换和审计记录
```

实际脚本入口见[工具说明](tools/README.md)。复验时请在隔离副本中运行会重写 `docs/`、`staging/`、映射或报告的脚本。

## 环境

项目工具链尽量保持项目内，不修改系统环境。

### 便携版 pandoc

安装在：

```text
tools/bin/pandoc/pandoc.exe
```

重新安装或更新：

```powershell
powershell -ExecutionPolicy Bypass -File tools/install_pandoc.ps1 -Force
```

在 PowerShell 中临时启用项目工具链（只影响当前窗口）：

```powershell
. .\tools\env.ps1
```

也可以直接使用包装脚本：

```powershell
.\tools\pandoc.cmd --version
```

### Python 虚拟环境

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
```

`pdfplumber` 只在 P5 做 PDF 附录时用到，单独放在 `requirements-pdf.txt`，需要时再装。

### 环境检查

```powershell
.\.venv\Scripts\python tools\verify_env.py
```

## 约定

- `sources/` 下的原文件只读，不直接修改。
- `docs/` 是正式版；Word 是构建产物，不反向手改。
- 题解库 `D:\MyProject\acm-icpc` 只读，抽取时记录 commit。
- 候选必须先进入 `staging/`，经过筛选和 dry-run 后才能合并。
- 每次合并产生一个 git commit，可 diff、可回滚。
