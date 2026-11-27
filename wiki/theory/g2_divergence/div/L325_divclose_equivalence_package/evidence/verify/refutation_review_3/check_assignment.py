#!/usr/bin/env python3
"""Grader check: does the L325 assignment carry the contract text whole?

docs/verification.md item 4 requires "the complete audit checklist and
report contract on this page, without a shortened substitute". This
program compares every quoted ``text`` block of the assignment with the
pinned revision's docs (read only by ``git -C <clone> show``):

- the report contract and audit checklist blocks must equal their whole
  sections, heading to next heading;
- every other block must occur verbatim in its source page (the one block
  the assignment says it shows "with its line breaks joined" is compared
  with whitespace collapsed);
- the statement block must equal the card's ``statement:`` field.

Usage:
    python3 -I check_assignment.py <clone> <revision> <assignment.md> <subject_root>

Exit 0 iff every check passes. Output is booleans and counts only.
"""

import os
import re
import subprocess
import sys

clone, revision, assignment_path, subject_root = sys.argv[1:5]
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


def section(text, heading):
    """Return a '## ' section from its heading to the next '## ' heading."""
    start = text.index(heading)
    following = text.find('\n## ', start + len(heading))
    return text[start:following if following >= 0 else len(text)].strip('\n')


def collapse(text):
    """Collapse runs of whitespace to single spaces."""
    return ' '.join(text.split())


assignment = open(assignment_path, encoding='utf-8').read()
blocks = re.findall(r'```text\n(.*?)\n```', assignment, re.S)
verification = source('docs/verification.md')
anatomy = source('docs/anatomy.md')
vetting = source('docs/approach_vetting.md')
print(f'{len(blocks)} quoted text blocks in the assignment')

print('Whole sections')
contract = section(verification, '## Report contract')
checklist = section(verification, '## Audit checklist')
evidence = section(anatomy, '## Evidence')
report('report contract block is the whole section', contract in blocks)
report('audit checklist block is the whole section', checklist in blocks)
report('anatomy Evidence block is the whole section', evidence in blocks)

print('Every block is verbatim from its source')
card = 'wiki/theory/g2_divergence/div/L325_divclose_equivalence_package/_index.md'
statement = re.search(r'^statement: \|\n((?:  .*\n)+)', source(card), re.M).group(1)
for index, block in enumerate(blocks, start=1):
    if block == statement.rstrip('\n'):
        where = 'L325 statement field'
    elif block in verification:
        where = 'docs/verification.md'
    elif block in anatomy:
        where = 'docs/anatomy.md'
    elif block in vetting:
        where = 'docs/approach_vetting.md'
    elif collapse(block) in collapse(vetting):
        where = 'docs/approach_vetting.md (line breaks joined)'
    else:
        # a block joining several paragraphs: each must be verbatim, in
        # source order; say whether text between them was left out unmarked
        paragraphs = block.split('\n\n')
        positions = [verification.find(p) for p in paragraphs]
        in_order = all(p >= 0 for p in positions) and positions == sorted(positions)
        adjacent = in_order and all(
            verification[positions[i] + len(paragraphs[i]):positions[i + 1]] == '\n\n'
            for i in range(len(paragraphs) - 1)
        )
        where = None
        if in_order:
            where = (f'docs/verification.md: {len(paragraphs)} paragraphs, each '
                     f'verbatim, in order; '
                     + ('adjacent' if adjacent else 'NOT adjacent (unmarked omission '
                        'between them)'))
    first = block.strip().split('\n')[0][:48]
    report(f'block {index} ({first!r}...)', where is not None, where or 'NOT FOUND')

print('Collatz-specific checklist item')
collatz = section(verification, '## Collatz-specific')
item = collatz[collatz.index('**Audit checklist.**'):].strip('\n')
report('Collatz audit-checklist paragraph quoted whole', item in blocks)

if failures:
    print(f'FAILURES: {failures}')
    sys.exit(1)
print('ALL ASSIGNMENT CHECKS PASS')
