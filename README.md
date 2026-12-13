# AlgorithmTextsEdit

算法手册的 Markdown 化、题解板子沉淀与 Word 重新排版项目。

**当前在 P3 筛选阶段。** [正式手册](docs/index.md) · [候选看板](staging/INDEX.md) · [精简报告与接续步骤](reports/project-cleanup.md) · [重构计划](算法手册重构计划.md)

## 当前状态

- **P0 基线已完成**：已归档 1 份 Word 和 4 份 PDF，记录 SHA256，配置项目内 Python 环境和便携 Pandoc。见[基线](sources/baseline.md)和 [P0 执行记录](reports/P0-执行记录.md)。
- **P1 Word → Markdown 及人工修订已完成**：历史修订见 [P1 修订记录](reports/P1-修订记录.md)。经 P3 整理后，[正式手册](docs/index.md)现有 7 个 Part、45 个编号小节和 2 个前置章节。
- **P2 题解 → 候选板子已完成**：盘点 [136 篇题解](reports/solutions-inventory.md)，整理出 45 个候选，其中 21 个[强烈推荐](staging/INDEX.md#强烈推荐)。见[候选审计](reports/snippet-audit.md)。
- **P3 进行中**：已按学习路线整理 Part 7，两份博弈候选保留参考。最新筛选进度见[候选看板](staging/INDEX.md)。`tools/review.py`、`tools/merge.py` 尚未实现，尚无候选合并 dry-run。
- **P4 Word / PDF 构建待实现**：`tools/build_docx.py`、`assets/reference.docx` 和正式构建产物均未就绪，尚未进行排版和 PDF 目检。
- **P5 PDF 附录可选**：原件已归档，尚未转成附录候选；不阻塞 P3/P4。

## 下一步

1. 优先处理[强烈推荐](staging/INDEX.md#强烈推荐)中仍待筛选的现有章节候选。按[评审说明](staging/README.md#评审)修改候选 `status`，再刷新看板。
2. 筛完现有小节的补充和变体后，按主题审批 `target: new` 的候选。实现 `review.py`、`merge.py`，按批次预览差异、确认并合并。
3. 按 [P3 统一评审清单](reports/p3-part7-review.md#p3-完成后的统一评审)复核正式稿，再进入 P4 排版。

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

实际脚本入口见[工具说明](tools/README.md)。复验早期 Word 初转和历史报告时请使用隔离副本。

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
- 题解库默认在同级 `acm-icpc/`，可用 `ACM_ICPC_ROOT` 指定根目录。题解只读，抽取时记录 commit。
- 候选必须先进入 `staging/`，经过筛选和 dry-run 后才能合并。
- 每次合并产生一个 git commit，可 diff、可回滚。
