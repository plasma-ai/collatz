"""Check correction C8 on the evidence page's front matter.

The old line must occur exactly once in the frozen extraction and in the
copy already corrected by C2-C4. The new line must be at most 72
characters. The corrected front matter is parsed as YAML when a parser is
available, and every remaining line that mentions "rank" in the corrected
evidence files is printed for review.
"""

import sys
from pathlib import Path

frozen = Path(sys.argv[1])
corrected = Path(sys.argv[2])

OLD = "  sampled windows: the window identity, the rank, contact and cross\n"
NEW = "  sampled windows: the window identity, the contact and cross\n"

ok = True
for label, path in (("frozen", frozen / "evidence/_index.md"),
                    ("after C2-C4", corrected / "evidence___index.md")):
    found = path.read_text().count(OLD)
    print(f"{label}: old line found {found} time(s)")
    ok &= found == 1
text = (corrected / "evidence___index.md").read_text().replace(OLD, NEW)
(corrected / "evidence___index.md").write_text(text)
longest = max(len(line) for line in NEW.splitlines())
print(f"new line length: {longest}")
ok &= longest <= 72
front = text.split("---\n")[1]
try:
    import yaml

    desc = yaml.safe_load(front)["desc"]
    print(f"parsed desc: {desc!r}")
except ImportError:
    print("no YAML parser available; front matter not parsed")
print("front matter after C8:")
print(front, end="")
for name in ("evidence___index.md", "evidence__main.py"):
    for number, line in enumerate((corrected / name).read_text().splitlines(), 1):
        if "rank" in line.lower():
            print(f"{name}:{number}: {line}")
print("C8 APPLIES" if ok else "C8 DOES NOT APPLY")
