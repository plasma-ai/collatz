"""Whole-suffix test of the translated Z state B back to Z1."""

from __future__ import annotations

from .extension_support import require
from .suffix_u import decode, row


def run():
    out = []
    checked = 0
    for s in (1, 2):
        for t in (1, 2):
            for a in range(1, 7):
                for c in range(1, 7):
                    for b in range(1, 97):
                        lab = [s] * a + [0] * b + [t] * c + [0]
                        K, A, D = row(lab)
                        num = 17 * (D - 630 * 3**K)
                        require(num % 9 == 0, 'num % 9 == 0')
                        v = decode(K + 5, A, num // 9)
                        checked += 1
                        if v:
                            item = dict(s=s, t=t, a=a, b=b, c=c, source=lab, target=v)
                            out.append(item)
    require(checked == 13824 and (not out), 'complete stated suffix failure')
