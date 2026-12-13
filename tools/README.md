# tools — 项目脚本

主要工具安装在项目内：

- 便携版 pandoc：`tools/bin/pandoc/pandoc.exe`
- Python 虚拟环境：`.venv/`

环境检查还需要 PATH 上的 Git、g++。`common.py` 集中维护路径和 Markdown 解析；题解库默认是项目同级的 `acm-icpc`，可用 `$env:ACM_ICPC_ROOT` 指定含 `solutions/` 的目录。

## 环境

在 PowerShell 中临时启用：

```powershell
. .\tools\env.ps1
```

安装 / 更新便携版 pandoc：

```powershell
powershell -ExecutionPolicy Bypass -File tools\install_pandoc.ps1 -Force
```

检查环境：

```powershell
.\.venv\Scripts\python.exe tools\verify_env.py
```

## 脚本

| 脚本 | 用途 | 阶段 |
|---|---|---|
| `install_pandoc.ps1` | 下载项目内便携版 pandoc | P0 |
| `env.ps1` | 临时把项目工具加入当前 PowerShell 的 PATH | P0 |
| `pandoc.cmd` | 直接调用项目内 pandoc | P0 |
| `verify_env.py` | 检查 Python 依赖、pandoc、git、g++ | P0 |
| `docx2md.py` | Word → Markdown，按章节拆分并编号 | P1（已实现） |
| `verify.py` | 对比源 docx 校验首次转换；人工修订后会有意不一致 | P1（已实现） |
| `audit_code.py` | 检查 docs 代码块，完整程序必须通过编译 | P1 修订（已实现） |
| `inventory.py` | 盘点题解库，生成 `solutions-inventory.csv`、`tags.yml`、`sections.yml` | P2（已实现） |
| `make_batches.py` | 把 136 篇题解分成 E1–E8 | P2（已实现） |
| `qa_snippets.py` | 默认或 `--check` 只读；`--rebuild` 刷新看板；`--import-inbox` 导入新稿 | P2/P3 |
| `sync_docs.py` | 按各 Part 的 `_order.yml` 检查正文、目录、统计和映射；`--write` 同步派生文件 | P3/P4 |
| `review.py` | 查看、接受、拒绝候选 | P3（待写） |
| `merge.py` | dry-run / 合并 / 回滚 | P3（待写） |
| `build_docx.py` | Markdown → Word / PDF | P4（待写） |
| `renumber.py` | 重新编号小节 | P3/P4（待写） |

日常评审见[候选操作说明](../staging/README.md#评审)。新增小节时，先维护正文文件头、一级标题及所属 Part 的 `_order.yml`，再运行 `sync_docs.py --write` 更新 `docs/index.md`、`docs/_meta.yml` 计数和 `assets/sections.yml`。`guide` 指向导读，不计入编号小节。`verify.py` 只用于初转对照。
