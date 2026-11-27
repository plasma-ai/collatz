"""Finite counterexample search for unique primitive factorization.

The proof uses shortest expanding suffixes; these exact checks are separate.
"""

from itertools import product
from pathlib import Path
import json


def coefficient(word):
    return 3 ** word.count("1"), 2 ** len(word)


def live(word):
    return all((lambda pq: pq[0] > pq[1])(coefficient(word[:i]))
               for i in range(1, len(word) + 1))


def primitive(word):
    p, q = coefficient(word)
    if p <= q:
        return False
    for i in range(1, len(word)):
        a, b = coefficient(word[:i])
        if a * q <= p * b:
            return False
    return True


count = live_count = 0
for length in range(1, 15):
    for bits in product("01", repeat=length):
        word = "".join(bits)
        counts = [1] + [0] * length
        for stop in range(1, length + 1):
            counts[stop] = sum(counts[start]
                               for start in range(stop)
                               if primitive(word[start:stop]))
        is_live = live(word)
        if counts[-1] != int(is_live):
            raise RuntimeError(f"factorization failure: {word} {counts[-1]} {is_live}")
        if is_live:
            live_count += 1
            stop = length
            while stop:
                start = stop - 1
                while start and (lambda pq: pq[0] <= pq[1])(coefficient(word[start:stop])):
                    start -= 1
                if not primitive(word[start:stop]):
                    raise RuntimeError(f"shortest-suffix failure: {word} {start} {stop}")
                stop = start
        count += 1

out = {"maximum_length": 14, "words_checked": count,
       "live_words": live_count,
       "obligation": "exactly one primitive factorization iff all nonempty prefixes expand"}
(Path(__file__).resolve().parents[1] / "output" / "factorization.json").write_text(json.dumps(out, indent=2) + "\n")
