# tools — 项目脚本

主要工具安装在项目内：

- 便携版 pandoc：`tools/bin/pandoc/pandoc.exe`
- Python 虚拟环境：`.venv/`

环境检查还需要 PATH 上的 Git、g++；编译审计使用 g++，P2 脚本读取外部题解库。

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
| `qa_snippets.py` | 校验、去重候选，生成 `staging/INDEX.md` | P2（已实现） |
| `review.py` | 查看、接受、拒绝候选 | P3（待写） |
| `merge.py` | dry-run / 合并 / 回滚 | P3（待写） |
| `build_docx.py` | Markdown → Word / PDF | P4（待写） |
| `renumber.py` | 重新编号小节 | P3/P4（待写） |

当前 `verify.py` 只做初转对照；覆盖当前手册结构与候选的统一校验入口尚未实现。[当前进度和复验结果](../README.md)见根目录。
