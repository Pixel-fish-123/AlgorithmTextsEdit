# staging — 候选板子

这里存放从题解库抽取、尚未合并进正式手册的候选内容。

## 目录

- `EXTRACTION_GUIDE.md`：P2 抽取规范（候选格式、ID、编译、禁止事项）。
- `inbox/E1 … E8/`：批次清单、摘要和待导入的新稿。首轮原稿可在 Git `56851d1` 的相同路径查阅。
- `snippets/<target>/`：已入库的候选正文与评审状态，每个 ID 只保留一份。
- `appendix/`：PDF 等附录候选（可选）。
- [INDEX.md](INDEX.md)：按推荐等级分组的只读看板，首轮看[强烈推荐](INDEX.md#强烈推荐)。

## 评审

从看板点开 ID，对照正式章节，只在候选文件的 YAML 头修改 `status`。有取舍时，在文件末尾的 `## P3 评审` 中记录理由和拟采用范围。新增章节须明确批准。

- `pending`：待筛选。
- `accepted`：你已同意，等待合并。
- `rejected`：不采用，保留追溯。
- `merged`：已合并进 `docs/`。

每批评审结束后，在项目根目录刷新看板。该命令只读取 `snippets/` 中的候选，校验通过后写 `staging/INDEX.md`。

```powershell
.\.venv\Scripts\python.exe tools\qa_snippets.py --rebuild
```

## 后续抽取

新稿按[抽取指南](EXTRACTION_GUIDE.md)放入 `inbox/E*/`。`--check` 只读检查在库和待导入候选、来源文件及看板同步情况。`--import-inbox` 校验通过后把新稿移入 `snippets/` 并刷新看板。ID、代码指纹或目标与标题重复时先人工取舍，再导入。编译列取自候选的记录。

## 原则

- 只收可复用的 C++ 模板、结构体、函数、关键写法。
- 不收整题代码；整题代码只作为来源链接。
- 每个候选必须有来源、目标章节、复杂度、坑点。
- 合并前必须经过 `merge.py --dry-run` 并确认差异；合并工具待实现。
- 这里是候选区，不是正式手稿；正式内容只写进 `docs/`。
