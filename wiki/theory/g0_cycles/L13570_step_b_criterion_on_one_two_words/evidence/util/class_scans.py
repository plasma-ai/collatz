"""Run the class scans of a further reader's program, and no other part of it.

The program verify/focused_report_2/refcheck.py checks five results in
turn. Its function class_scan and the last lines of its main block concern
the claim of this folder. This file loads the program without running its
main block, calls class_scan on the words of those lines in the same
modes, and prints what each call returns.

It adds no check of its own. class_scan compares, by assertions, the
classes t with J(t) < 1 that it finds, the zero class included, with the
classes that the criterion predicts, and it accounts for every class.
evidence/main.py runs this file with assertions kept and compares the
printed lines with kept ones.
"""

from __future__ import annotations

import importlib.util
from itertools import product
from pathlib import Path

PROGRAM = (
    Path(__file__).resolve().parent.parent / 'verify' / 'focused_report_2' / 'refcheck.py'
)

# the words of the program's main block, digits being letters
LONGER = (
    '1222',
    '11222' * 3,
    '111122222222122',
    '1' * 9 + '2' * 14,
    '11212222' * 3,
    '1222' * 6,
)


def load_class_scan():
    """Return class_scan from the program, loaded as a module."""
    spec = importlib.util.spec_from_file_location('refcheck', PROGRAM)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.class_scan


def main() -> None:
    """Run the scans of the program's main block and print their results."""
    class_scan = load_class_scan()

    # every word of 1s and 2s with positive conductor up to length 7,
    # class by class
    words = found = 0
    for k in range(1, 8):
        for w in product((1, 2), repeat=k):
            if 2 ** sum(w) > 3**k:
                found += len(class_scan(w, True)[1])
                words += 1
    print('words to length 7', words, found)

    # the longer words: class by class up to length 15, where the batched
    # scan is run as well, and batched alone beyond
    for w in LONGER:
        direct = len(w) <= 15
        print('classes', w, *class_scan(w, flat=direct))
        if direct:
            print('batched', w, *class_scan(w))


if __name__ == '__main__':
    main()
