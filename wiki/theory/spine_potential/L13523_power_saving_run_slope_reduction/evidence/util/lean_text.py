"""Text checks on the Lean files kept with the claim. They compare text and run no Lean.

`forbidden_lines` lists, for a Lean text, the lines that use outside a comment a
word through which a file can prove less than its statements say: `sorry`,
`admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`,
`opaque`, `#eval`, `open Lean`, `elab` and `macro`.

`option_lines` lists the `set_option` lines of a Lean text.

`prefix_difference` compares two Lean texts after their import lines and their
head comments: it returns the number of the first line of the shorter text,
its trailing blank lines and `#` commands dropped, that the longer text does
not have at the same place, or `None` when the shorter text is a prefix of the
longer.

`statement_differences` compares a statement file with a proof file. The
statement file gives definitions, each from its docstring to the next
docstring, and then the theorems `admissible_of_powerSaving` and
`l527_of_powerSaving`, each with a placeholder for its proof. The function
returns the definitions that the proof file does not hold verbatim and the
theorems whose signature differs, apart from white space.
"""

from __future__ import annotations

import re

FORBIDDEN = (
    'sorry',
    'admit',
    'axiom',
    'native_decide',
    'unsafe',
    'implemented_by',
    'extern',
    'opaque',
    '#eval',
    'open Lean',
    'elab',
    'macro',
)
THEOREMS = ('admissible_of_powerSaving', 'l527_of_powerSaving')
FIRST_THEOREM = '/-- Clause (b): a power saving for the count makes every slope'


def code_lines(text: str) -> list[tuple[int, str]]:
    """Return the numbered lines of a Lean text with its comments removed."""
    result = []
    in_comment = False
    for number, line in enumerate(text.split('\n'), 1):
        code = line
        if in_comment:
            if '-/' not in code:
                continue
            in_comment = False
            code = code.split('-/', 1)[1]
        while '/-' in code:
            before, rest = code.split('/-', 1)
            if '-/' in rest:
                code = before + rest.split('-/', 1)[1]
            else:
                code = before
                in_comment = True
        result.append((number, code.split('--', 1)[0]))
    return result


def forbidden_lines(text: str) -> dict[str, list[int]]:
    """Return, for each forbidden word, the lines that use it outside a comment."""
    lines = code_lines(text)
    hits = {}
    for word in FORBIDDEN:
        pattern = re.compile(r'(?<![\w.])' + re.escape(word) + r'(?![\w])')
        found = [number for number, code in lines if pattern.search(code)]
        if found:
            hits[word] = found
    return hits


def option_lines(text: str) -> list[str]:
    """Return the `set_option` lines of a Lean text, stripped."""
    return [line.strip() for line in text.split('\n') if 'set_option' in line]


def body(text: str) -> list[str]:
    """Return the lines of a Lean text after its import lines and its head comment."""
    lines = [line for line in text.split('\n') if not line.startswith('import ')]
    while lines and not lines[0].strip():
        lines.pop(0)
    if lines and lines[0] == '/-!':
        lines = lines[lines.index('-/') + 1 :]
    while lines and not lines[0].strip():
        lines.pop(0)
    return lines


def prefix_difference(shorter: str, longer: str) -> int | None:
    """Return the first line of `shorter` that `longer` lacks at the same place."""
    first, second = body(shorter), body(longer)
    while first and (not first[-1].strip() or first[-1].startswith('#')):
        first.pop()
    for number, line in enumerate(first):
        if number >= len(second) or second[number] != line:
            return number + 1
    return None


def signature(text: str, name: str) -> str | None:
    """Return the signature of a theorem, with white space normalized."""
    found = re.search(r'theorem ' + name + r'\b(.*?):=', text, re.DOTALL)
    return ' '.join(found.group(1).split()) if found else None


def statement_differences(statement: str, proof: str) -> list[str]:
    """Return the names of the definitions and theorems that differ in the two files."""
    first = statement.index('namespace Reduction')
    last = statement.index(FIRST_THEOREM)
    declarations = re.split(r'\n(?=/--)', statement[first:last])
    differences = []
    for declaration in declarations:
        if not declaration.startswith('/--'):
            continue
        if declaration.rstrip('\n') not in proof:
            named = re.search(r'def (\w+)', declaration)
            differences.append(named.group(1) if named else declaration[:40])
    for name in THEOREMS:
        ours, theirs = signature(statement, name), signature(proof, name)
        if ours is None or ours != theirs:
            differences.append(name)
    return differences
