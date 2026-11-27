#!/usr/bin/env python3
"""Grader's commission checks for the L93 refutation-charge review.

What this checks
----------------
1. Extraction fidelity. Every file under the frozen extraction equals the
   lines its MANIFEST.tsv cut names, taken from the pinned revision that the
   manifest records. Whole files must match byte for byte. Excerpts must equal
   the named line ranges; a range marked "(prefix)" must be a nonempty prefix
   of that line. For the L93 card excerpt it also checks the cut boundaries:
   the line after the statement block starts a new top-level key, and the
   three travelling paragraphs end at a blank line. It prints match flags
   only, never the text outside the cut.
2. Ledger rows. The L-numbers in the L93 subject files (card excerpt, proof,
   evidence index, main.py) are exactly L26, L37 and L62 besides L93 itself,
   which is the list in assignment section 2.
3. Verbatim quotations. Each block that assignment.md labels verbatim
   (Appendices A to D, the section 8 exclusions, the three section 1 verdict
   paragraphs) occurs as a contiguous run of lines in docs/verification.md,
   docs/anatomy.md or docs/approach_vetting.md at the pinned revision.
4. Filing. review/report.md equals the reviewer's returned text between the
   marker lines '===== BEGIN report.md =====' and '===== END report.md ====='
   in the `problems` field of review/reviewer_return.json.

It reads the repository only through `git show <revision>:<path>`, and never
prints the revision. Deterministic; standard library only; exit 0 iff every
check passes.

Rerun:
  python3 commission_check.py <repo> <L93 folder>
where <L93 folder> holds assignment.md, subject/ and review/.
"""

import json
import os
import re
import subprocess
import sys

FAILURES = []


def check(name, ok, detail=''):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}"
          + (f' -- {detail}' if detail and not ok else ''))
    if not ok:
        FAILURES.append(name)
    return ok


def git_show(repo, rev, path):
    """Bytes of <rev>:<path> from the repository, read-only."""
    return subprocess.run(['git', '-C', repo, 'show', f'{rev}:{path}'],
                          check=True, capture_output=True).stdout


def parse_cut(cut):
    """'whole' -> None; 'lines 1,13-52,33(prefix)' -> [(lo, hi, prefix)]."""
    if cut == 'whole':
        return None
    out = []
    for part in cut[len('lines '):].split(','):
        prefix = part.endswith('(prefix)')
        part = part.replace('(prefix)', '')
        lo, _, hi = part.partition('-')
        out.append((int(lo), int(hi or lo), prefix))
    return out


def leg_extraction(repo, folder):
    """Each subject file equals its manifest cut at the pinned revision."""
    rows = []
    with open(os.path.join(folder, 'subject', 'MANIFEST.tsv')) as f:
        header = f.readline().rstrip('\n').split('\t')
        for line in f:
            rows.append(dict(zip(header, line.rstrip('\n').split('\t'))))
    revs = {r['revision'] for r in rows}
    check('manifest names one pinned revision for every file', len(revs) == 1)
    for r in rows:
        src = git_show(repo, r['revision'], r['repo_path'])
        sub = open(os.path.join(folder, r['subject_path']), 'rb').read()
        ranges = parse_cut(r['cut'])
        if ranges is None:
            ok = src == sub
        else:
            lines = src.splitlines(keepends=True)
            body, ok = b'', True
            for lo, hi, prefix in ranges:
                if prefix:
                    # the excerpt ends inside this line; the extraction adds
                    # only the file-final newline after the kept prefix
                    rest = sub[len(body):]
                    kept = rest[:-1] if rest.endswith(b'\n') else rest
                    ok &= (bool(kept) and b'\n' not in kept
                           and lines[lo - 1].startswith(kept))
                    body += rest
                else:
                    body += b''.join(lines[lo - 1:hi])
            ok &= body == sub
        check(f"extraction: {r['repo_path']} equals cut '{r['cut']}'", ok)
        if r['repo_path'].endswith('L93_entry_sequence_realizer/_index.md'):
            lines = src.splitlines()
            # statement block ends at line 52: line 53 is a new top-level key
            nxt = lines[52].decode()
            check('L93 card: the excerpted statement block is complete '
                  '(next source line starts a new top-level key)',
                  re.match(r'^[A-Za-z_]+:', nxt) is not None)
            check('L93 card: the travelling paragraphs start at '
                  '**Conventions.** and end at a blank line',
                  lines[119].startswith(b'**Conventions.**')
                  and lines[169].strip() == b'')
    return revs.pop()


def leg_ledger_rows(folder):
    """L-numbers in the L93 subject files match assignment section 2."""
    base = os.path.join(folder, 'subject', 'wiki', 'theory', 'spine_potential',
                        'L93_entry_sequence_realizer')
    found = set()
    for rel in ('_index.md', '_proof.md', 'evidence/_index.md',
                'evidence/main.py'):
        found |= set(re.findall(r'\bL\d+\b', open(os.path.join(base, rel)).read()))
    check('ledger rows: subject cites exactly L26, L37, L62 (besides L93)',
          found - {'L93'} == {'L26', 'L37', 'L62'}, f'{sorted(found)}')


def block(text, start, stop):
    """Lines from the line starting with `start` up to the line before the
    line starting with `stop`, trailing blank lines dropped."""
    lines = text.split('\n')
    i = next(k for k, s in enumerate(lines) if s.startswith(start))
    j = next(k for k in range(i + 1, len(lines)) if lines[k].startswith(stop))
    out = lines[i:j]
    while out and not out[-1].strip():
        out.pop()
    return out


def contiguous(needle, hay):
    """Does the list `needle` occur as a contiguous run in `hay`?"""
    n = len(needle)
    return n > 0 and any(hay[k:k + n] == needle for k in range(len(hay) - n + 1))


def leg_verbatim(repo, rev, folder):
    """Assignment's verbatim blocks occur in the pinned docs."""
    a = open(os.path.join(folder, 'assignment.md')).read()
    ver = git_show(repo, rev, 'docs/verification.md').decode().split('\n')
    ana = git_show(repo, rev, 'docs/anatomy.md').decode().split('\n')
    app = git_show(repo, rev, 'docs/approach_vetting.md').decode().split('\n')
    blocks = [
        ('Appendix A (report contract)', ver,
         block(a, '## Report contract', '## Appendix B.')),
        ('Appendix B (audit checklist)', ver,
         block(a, '## Audit checklist', "From the same page's")),
        ('Appendix B (Collatz-specific item)', ver,
         block(a, '**Audit checklist.** The canonical', '## Appendix C.')),
        ('Appendix C (assignment rule)', ver,
         block(a, 'For a review seeking tier 1, the assignment contains:',
               '## Appendix D.')),
        ('Appendix D (anatomy Evidence)', ana,
         block(a, '## Evidence', 'From `docs/approach_vetting.md`')),
        ('Appendix D (approach_vetting computations)', app,
         block(a + '\n<END>', '## Use computations to decide something',
               '<END>')),
        ('section 8 exclusions', ver,
         block(a, '**Exclusions.** Do not supply', 'For this review:')),
        ('section 1 verdict paragraph 1', ver,
         block(a, 'Distinguish a disproof', 'If only the proposed')),
        ('section 1 verdict paragraph 2', ver,
         block(a, 'If only the proposed', 'Write **refutation-failed**')),
        ('section 1 verdict paragraph 3', ver,
         block(a, 'Write **refutation-failed**', '## 2.')),
    ]
    for name, doc, lines in blocks:
        if name.startswith('section 1'):
            # these quotes may stop mid-line at a sentence end: compare the
            # running text, whitespace-normalized
            quote = ' '.join(' '.join(lines).split())
            ok = quote.endswith('.') and quote in ' '.join(' '.join(doc).split())
            check(f'verbatim: {name} occurs in the pinned doc as running text '
                  f'ending at a sentence end', ok)
            continue
        check(f'verbatim: {name} ({len(lines)} lines) occurs in the pinned doc',
              contiguous(lines, doc))


def leg_filing(folder):
    """report.md equals the reviewer's returned text between the markers."""
    d = json.load(open(os.path.join(folder, 'review', 'reviewer_return.json')))
    p = d['problems']
    begin, end = '===== BEGIN report.md =====\n', '\n===== END report.md ====='
    ok_markers = p.count(begin) == 1 and p.count(end) == 1
    returned = p[p.index(begin) + len(begin):p.index(end)] + '\n'
    filed = open(os.path.join(folder, 'review', 'report.md'),
                 encoding='utf-8').read()
    check('filing: exactly one BEGIN and one END marker line', ok_markers)
    check('filing: report.md equals the returned text between the marker '
          'lines, newline-terminated', filed == returned,
          f'{len(filed)} vs {len(returned)} characters')
    check('filing: returned verdict field is refutation-failed, spelled in '
          'full', d['verdict'] == 'refutation-failed')
    on_disk = sorted(os.path.join(folder, 'review', f)
                     for f in os.listdir(os.path.join(folder, 'review'))
                     if f.endswith(('.py', '.out')))
    listed = sorted(os.path.normpath(f) for f in d['files'])
    check('filing: the returned file list is exactly the programs and '
          'outputs on disk', [os.path.normpath(f) for f in on_disk] == listed)


def main():
    if len(sys.argv) != 3:
        print('usage: commission_check.py REPO L93_FOLDER')
        return 2
    repo, folder = sys.argv[1], sys.argv[2]
    rev = leg_extraction(repo, folder)
    leg_ledger_rows(folder)
    leg_verbatim(repo, rev, folder)
    leg_filing(folder)
    if FAILURES:
        print(f'FAILURES ({len(FAILURES)}): ' + '; '.join(FAILURES))
        return 1
    print('ALL COMMISSION CHECKS PASS')
    return 0


if __name__ == '__main__':
    sys.exit(main())
