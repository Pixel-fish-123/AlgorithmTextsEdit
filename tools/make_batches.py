"""Create staging/inbox/E*/_files.txt for the P2 extraction batches."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS = Path(r"D:\MyProject\acm-icpc\solutions")
INBOX = ROOT / "staging" / "inbox"

E7_FOLDERS = {
    "ccpc_2025_invitation_zhengzhou",
    "icpc_2024_online_ver2",
    "icpc_2025_henan",
    "icpc_2025_online_ver2",
    "icpc_2026_online_ver1",
    "icpc_2026_online_ver2",
    "nowcoder",
    "nowcoder_summer_holiday_competition3",
    "nowcoder_summer_holiday_competition4",
    "nowcoder_summer_holiday_competition6",
    "nowcoder_summer_holiday_competition7",
    "hdu",
    "original_problems",
}

E8_FOLDERS = {"greedy_tuition", "atcoder", "leetcode"}


def chunks(items: list[Path], count: int) -> list[list[Path]]:
    result: list[list[Path]] = []
    base, extra = divmod(len(items), count)
    start = 0
    for i in range(count):
        size = base + (1 if i < extra else 0)
        result.append(items[start : start + size])
        start += size
    return result


def main() -> int:
    files = sorted(SOLUTIONS.glob("**/*.md"))
    codeforces = [p for p in files if p.parent.name == "codeforces"]
    luogu = [p for p in files if p.parent.name == "luogu"]
    e7 = [p for p in files if p.parent.name in E7_FOLDERS]
    e8 = [p for p in files if p.parent.name in E8_FOLDERS]

    batches: dict[str, list[Path]] = {}
    for name, group in zip(["E1", "E2", "E3", "E4"], chunks(codeforces, 4)):
        batches[name] = group
    for name, group in zip(["E5", "E6"], chunks(luogu, 2)):
        batches[name] = group
    batches["E7"] = e7
    batches["E8"] = e8

    assigned = [p for group in batches.values() for p in group]
    if len(assigned) != len(files):
        raise SystemExit(f"batch mismatch: {len(assigned)} assigned, {len(files)} total")

    for name, group in batches.items():
        folder = INBOX / name
        folder.mkdir(parents=True, exist_ok=True)
        lines = [p.relative_to(SOLUTIONS).as_posix() for p in group]
        (folder / "_files.txt").write_text(
            "\n".join(lines) + "\n", encoding="utf-8", newline="\n"
        )
        print(f"{name}: {len(group)}")
    print(f"total: {len(assigned)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
