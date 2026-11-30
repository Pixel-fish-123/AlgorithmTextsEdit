# staging — 候选板子

这里存放从题解库抽取、尚未合并进正式手册的候选内容。

## 目录

- `EXTRACTION_GUIDE.md`：P2 抽取规范（候选格式、ID、编译、禁止事项）。
- `inbox/E1 … E8/`：子代理的原始产出，按批次分目录。
- `snippets/<target>/`：去重、编号后的候选板子，供筛选。
- `appendix/`：PDF 等附录候选（可选）。
- `INDEX.md`：总看板，45 个候选，用来勾选采用 / 拒绝。
- `SHORTLIST.md`：21 个“强烈推荐”候选，第一轮筛选先看这个。

## P2 流程

```text
tools/inventory.py        # 盘点 136 篇题解、生成 tags.yml / sections.yml
tools/make_batches.py     # 分 8 个批次，写 inbox/E*/_files.txt
8 个抽取子代理           # 写 inbox/E*/*.md 和 _summary.md
tools/qa_snippets.py      # 校验、去重、复制到 snippets/、生成 INDEX.md
```

`inbox/` 保留 P2 的 `status: pending`；P3 在 `snippets/` 中记录评审状态。已有评审时用 `tools/qa_snippets.py --check` 只读校验 P2 输入；生成或重建 P2 产物请使用隔离副本，以免覆盖评审。已完成的评审见[看板](INDEX.md)。

## 候选状态

每个候选文件头部有 YAML：

```yaml
status: pending   # pending / accepted / rejected / merged
```

- `pending`：待筛选。
- `accepted`：你已同意，等待合并。
- `rejected`：不采用，保留追溯。
- `merged`：已合并进 `docs/`。

## 原则

- 只收可复用的 C++ 模板、结构体、函数、关键写法。
- 不收整题代码；整题代码只作为来源链接。
- 每个候选必须有来源、目标章节、复杂度、坑点。
- 合并前必须经过 `merge.py --dry-run`。
- 这里是候选区，不是正式手稿；正式内容只写进 `docs/`。
