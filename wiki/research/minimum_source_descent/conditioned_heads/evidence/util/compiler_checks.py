"""Finite reservoir census, without search floors or node caps."""
import random

from .head_replay import verify
from .reservoir import require
from .reservoir_scan import scan, slopes


def main():
    require([len(slopes(3, neg, core)) for core in (1, 5) for neg in (False, True)]
            == [40, 52, 25, 35], 'complete slope counts')
    rng = random.Random(384319)
    words = ['B'+''.join(rng.choice('AB') for _ in range(2999)) for _ in range(300)]
    rows = []
    replayed = 0
    for word in words:
        hits = {(core, neg): scan(word, negative=neg, core=core)
                for core in (1, 5) for neg in (False, True)}
        for (core, neg), found in hits.items():
            for hit in found:
                verify(word, hit, core, int(neg))
                replayed += 1
        rows.append(hits)
    for horizon in (64, 100, 200, 500, 1000, 2000, 3000):
        t = 3*(3+horizon)
        zero = sum(any(h['source_steps'] <= t for core in (1, 5)
                       for h in row[core, False]) for row in rows)
        one = sum(any(h['source_steps'] <= t for found in row.values() for h in found)
                  for row in rows)
        require((zero, one) == (8, 34), ('q=1 census', horizon, zero, one))
    require(replayed == 92, 'all 92 individual heads independently replayed')
    extra_heads = 0
    combined = []
    for i, word in enumerate(words[:120]):
        baseline_zero = any(h['source_steps'] <= 3009 for core in (1, 5)
                            for h in rows[i][core, False])
        baseline_one = any(h['source_steps'] <= 3009 for found in rows[i].values() for h in found)
        extra_zero = extra_one = False
        for q in (5, 7, 10):
            for core in (1, 5):
                for neg in (False, True):
                    found = scan(word[:1000], negative=neg, core=core, reservoir=q)
                    extra_zero |= bool(found) and not neg
                    extra_one |= bool(found)
                    for hit in found:
                        verify(word[:1000], hit, core, int(neg), reservoir=q)
                        extra_heads += 1
        combined.append((baseline_zero or extra_zero, baseline_one or extra_zero or extra_one))
    require(extra_heads == 2, 'two additional heads from reservoir -5')
    zero = sum(any(h['source_steps'] <= 3009 for core in (1, 5)
                   for h in row[core, False]) for row in rows[:120])
    one = sum(any(h['source_steps'] <= 3009 for found in row.values() for h in found)
              for row in rows[:120])
    require((zero, one) == (4, 16), '120-word reservoir -1 census')
    require(tuple(sum(row[i] for row in combined) for i in (0, 1)) == (5, 17),
            '120-word combined reservoir census')
    print('300 words x 3000 blocks, 120 x 1000 cycle-reservoir tests, 282 native head replays.')
