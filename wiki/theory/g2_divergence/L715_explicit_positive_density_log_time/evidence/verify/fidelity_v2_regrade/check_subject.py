"""Check the frozen L715 subject against the pinned revision.

For each MANIFEST.tsv row: a verbatim file must equal the repository blob at
the pinned revision byte for byte; an extract must equal the kept repository
lines, in order, with the omitted ranges replaced by preparer marker lines.
Also checks that report.md equals the reviewer's returned summary text from
its title line onward, plus one final newline.

The pinned revision is the default branch as committed at
2026-11-11T00:13:33Z. Rerun (read-only on the repository):
    git -C <collatz clone> fetch -q origin
    REV=$(git -C <collatz clone> rev-list -1 --first-parent \
        --before='2026-11-11T00:13:34Z' origin/main)
    nice -n 10 python3 -I check_subject.py <collatz clone> "$REV" \
        ../subject ../review > check_subject_output.txt
"""

import json
import re
import subprocess
import sys
from pathlib import Path


def repo_bytes(repo, rev, path):
    return subprocess.run(
        ["git", "-C", repo, "show", f"{rev}:{path}"],
        check=True, capture_output=True,
    ).stdout


def blob_id(repo, rev, path):
    return subprocess.run(
        ["git", "-C", repo, "rev-parse", f"{rev}:{path}"],
        check=True, capture_output=True, text=True,
    ).stdout.strip()


def parse_ranges(kept):
    ranges = []
    for part in kept.split(","):
        a, b = part.split("-")
        ranges.append((int(a), int(b)))
    return ranges


def expected_extract(lines, ranges):
    out = []
    pos = 1
    for a, b in ranges:
        if a > pos:
            out.append(f"[extraction cut: repository lines {pos}-{a - 1} omitted]")
        out.extend(lines[a - 1:b])
        pos = b + 1
    if pos <= len(lines):
        out.append(f"[extraction cut: repository lines {pos}-{len(lines)} omitted]")
    return out


def main():
    repo, rev, subject, review = sys.argv[1:5]
    subject = Path(subject)
    review = Path(review)
    rows = (subject / "MANIFEST.tsv").read_text().splitlines()
    header = rows[0].split("\t")
    failures = 0
    listed = set()
    for row in rows[1:]:
        rec = dict(zip(header, row.split("\t")))
        listed.add(rec["subject_path"])
        got = (subject / rec["subject_path"]).read_bytes()
        repo_b = repo_bytes(repo, rev, rec["repository_path"])
        bid = blob_id(repo, rev, rec["repository_path"])
        ok_blob = bid == rec["blob_sha"]
        ok_sizes = (len(repo_b) == int(rec["blob_bytes"])
                    and len(got) == int(rec["subject_bytes"]))
        if rec["kind"] == "verbatim":
            ok_body = got == repo_b
        else:
            lines = repo_b.decode().split("\n")
            if lines and lines[-1] == "":
                lines = lines[:-1]
            want = expected_extract(lines, parse_ranges(rec["kept_lines"]))
            ok_body = got.decode() == "\n".join(want) + "\n"
        status = "OK" if ok_blob and ok_sizes and ok_body else "MISMATCH"
        failures += status != "OK"
        print(f"{status}\t{rec['kind']}\tblob={ok_blob}\tsizes={ok_sizes}"
              f"\tbody={ok_body}\t{rec['subject_path']}")
    on_disk = {str(p.relative_to(subject)) for p in subject.rglob("*")
               if p.is_file()} - {"MANIFEST.tsv"}
    extra = sorted(on_disk - listed)
    missing = sorted(listed - on_disk)
    print(f"files on disk not in MANIFEST.tsv: {extra}")
    print(f"MANIFEST.tsv rows with no file: {missing}")
    failures += len(extra) + len(missing)

    ret = json.loads((review / "reviewer_return.json").read_text())
    summary = ret["summary"]
    title = "# L715 Whole-Statement Fidelity Review"
    body = summary[summary.index(title):]
    report = (review / "report.md").read_text()
    same = report == body + "\n"
    print(f"report.md == returned summary from title line + final newline: {same}")
    failures += not same
    print(f"failures: {failures}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
