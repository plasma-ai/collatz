#!/usr/bin/env python3
"""Grader check: does the L325 extraction hold the frozen bytes, cut as stated?

For every file the manifest lists, this program compares the extracted
bytes with the file at the pinned revision, read only by
``git -C <clone> show <revision>:<path>``:

- a whole-file entry must be byte-identical;
- a cut entry must consist of verbatim fragments of the source, in source
  order, with each withheld span replaced by its marker.

Output is limited to booleans and character counts. The program never
prints source text, so withheld standing remarks and the withheld proof
note do not reach the reader. It also checks that ``subject/`` holds no
file the manifest does not list (no bytecode, no stray writes).

Usage:
    python3 -I check_extraction.py <clone> <revision> <subject_root>

The revision is the private pinned revision named in the assignment; it is
an argument so that no commit id is written into this record.
Exit 0 iff every check passes.
"""

import csv
import os
import re
import subprocess
import sys

clone, revision, subject_root = sys.argv[1], sys.argv[2], sys.argv[3]
failures = []


def report(name, ok, detail=''):
    """Print one named check and record a failure."""
    if not ok:
        failures.append(name)
    suffix = f' -- {detail}' if detail else ''
    print(f"  [{'ok' if ok else 'FAIL'}] {name}{suffix}")


def source(path):
    """Return the text of ``path`` at the pinned revision."""
    return subprocess.run(
        ['git', '-C', clone, 'show', f'{revision}:{path}'],
        check=True, capture_output=True,
    ).stdout.decode('utf-8')


def fragments_in_order(fragments, text):
    """Return (all found in order, gap lengths) for fragments of ``text``."""
    position, gaps = 0, []
    for index, fragment in enumerate(fragments):
        found = text.find(fragment, position)
        if found < 0:
            return False, gaps
        if index > 0:
            gaps.append(found - position)
        position = found + len(fragment)
    return True, gaps


MARKER = re.compile(r'\[withheld: [^\]]*\]')
PREPARER_COMMENT = re.compile(r'<!-- Preparer\'s extraction.*?-->\n*', re.S)

with open(os.path.join(subject_root, 'MANIFEST.tsv'), encoding='utf-8') as handle:
    rows = list(csv.DictReader(handle, delimiter='\t'))

print('Whole files and cut files against the pinned revision')
for row in rows:
    path = row['repository_path']
    extracted = open(os.path.join(subject_root, path), encoding='utf-8').read()
    original = source(path)
    if row['cut'].startswith('whole file') and 'less' not in row['cut']:
        report(f'{path}: byte-identical', extracted == original)
        continue
    # cut file: drop the preparer's comment, split on markers, and require
    # each piece (split further on blank lines) to occur in source order
    body = PREPARER_COMMENT.sub('', extracted)
    pieces = []
    for chunk in MARKER.split(body):
        for paragraph in (p for p in chunk.split('\n\n') if p.strip()):
            if paragraph in original:
                pieces.append(paragraph)
                continue
            # a front-matter or table extract keeps only some keys or rows:
            # split into key blocks (a line plus its indented continuation)
            # or single lines, each of which must be verbatim
            blocks = []
            for line in paragraph.split('\n'):
                if blocks and line.startswith('  '):
                    blocks[-1] += '\n' + line
                else:
                    blocks.append(line)
            pieces.extend(b for b in blocks if b.strip())
    ok, gaps = fragments_in_order(pieces, original)
    markers = len(MARKER.findall(body))
    report(f'{path}: {len(pieces)} verbatim fragments in source order',
           ok, f'{markers} withheld marker(s); kept {len(body)} of '
           f'{len(original)} characters')

print('Statement field of L325 is whole')
card = 'wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md'
card_source = source(card)
statement = re.search(r'^statement: \|\n((?:  .*\n)+)', card_source, re.M).group(0)
extracted_card = open(os.path.join(subject_root, card), encoding='utf-8').read()
report('L325 statement field verbatim and complete', statement in extracted_card)

print('Shape of each withheld span inside kept text (lengths only)')


def withheld_spans(extracted_paragraph, original):
    """Return the source spans that the markers in a kept paragraph replace."""
    parts = MARKER.split(extracted_paragraph)
    pattern = '(.*?)'.join(re.escape(part) for part in parts)
    match = re.search(pattern, original, re.S)
    return None if match is None else list(match.groups())


def balanced(span):
    """Return whether round parentheses balance and never go negative."""
    depth = 0
    for character in span:
        depth += {'(': 1, ')': -1}.get(character, 0)
        if depth < 0:
            return False
    return depth == 0


card_body = PREPARER_COMMENT.sub('', extracted_card)
for paragraph in card_body.split('\n\n'):
    if not MARKER.search(paragraph):
        continue
    spans = withheld_spans(paragraph, card_source)
    label = paragraph.split('**')[1] if paragraph.startswith('**') else '?'
    report(f'L325 card "{label}": every marker replaces one in-paragraph span',
           spans is not None and all('\n\n' not in s for s in spans),
           'span lengths ' + (', '.join(str(len(s)) for s in spans) if spans else '-'))
    if spans:
        # a span is a parenthetical remark, or the inside of one whose
        # parentheses stay in the kept text
        report(f'L325 card "{label}": spans are parenthetical remarks',
               all(balanced(s) and (s.startswith('(') and s.endswith(')')
                                    or '(' not in s) for s in spans))
for path, kind in (
    ('wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_proof.md',
     'one paragraph, no heading'),
    ('wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/_index.md',
     'one paragraph starting with a wiki link'),
):
    extracted = open(os.path.join(subject_root, path), encoding='utf-8').read()
    original = source(path)
    spans = withheld_spans(extracted, original)
    single = spans is not None and len(spans) == 1
    span = spans[0].strip('\n') if single else ''
    shape = '\n\n' not in span and not re.search(r'^#', span, re.M)
    if kind.endswith('wiki link'):
        shape = shape and span.startswith('[[')
    report(f'{path.rsplit("/", 2)[-2]}/{path.rsplit("/", 1)[-1]}: '
           f'the marker replaces {kind}', single and shape and bool(span),
           f'span length {len(span)}')

print('Frozen standing rows')
standing = source('wiki/standing.md')
wanted = [line for line in standing.splitlines()
          if re.match(r'^\| (L63|L92|L326|L683) \|', line) or line.startswith('| id |')
          or line.startswith('| --- |')]
extracted_standing = open(os.path.join(subject_root, 'wiki/standing.md'),
                          encoding='utf-8').read().splitlines()
report('header and four rows equal the pinned rows',
       [line for line in extracted_standing if line.startswith('|')] == wanted,
       f'{len(wanted)} lines')

print('No files outside the manifest')
listed = {os.path.normpath(row['subject_path'][len('subject/'):]) for row in rows}
listed.add('MANIFEST.tsv')
present = {
    os.path.normpath(os.path.relpath(os.path.join(root, name), subject_root))
    for root, _, names in os.walk(subject_root) for name in names
}
report('subject/ holds exactly the manifest files', present == listed,
       f'{len(present)} files present, {len(listed)} listed')

if failures:
    print(f'FAILURES: {failures}')
    sys.exit(1)
print('ALL EXTRACTION CHECKS PASS')
