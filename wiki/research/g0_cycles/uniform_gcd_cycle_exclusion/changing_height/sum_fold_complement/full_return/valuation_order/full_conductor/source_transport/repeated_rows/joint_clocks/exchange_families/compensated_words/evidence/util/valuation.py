"""Bounded-defect checks with a fail-closed finite cylinder implementation."""
from pathlib import Path
import subprocess
import tempfile

from core import need, v2


def brute(H, d, nmax):
    events = []
    for v in range(1, (d - 1) // 3 + 1, 2):
        z, count, word = v, 0, []
        for _ in range(4000):
            raw = 3 * z - d
            a = v2(raw)
            z = raw // (1 << a)
            word.append(a)
            if a > H:
                s = abs(z)
                kind = 'T' if a >= 2 * H + 2 else ('E' if 3 * s >= d else 'R')
                events.append((kind, v, a, count, s, tuple(word)))
            count += a >= 2
            if count > nmax:
                break
        else:
            raise ArithmeticError("brute force step cap")
    return events


def parse(lines):
    result = []
    for line in lines:
        if len(line) > 1 and line[0] in 'TER' and line[1] == ' ':
            kind, v, a, count, s, word = line.split(' ', 5)
            result.append((kind, int(v), int(a), int(count), int(s),
                           tuple(int(x) for x in word.strip()[1:-1].split(','))))
    return result


def bounds(util, scratch):
    scratch.mkdir(parents=True, exist_ok=True)
    count = events = 0
    with tempfile.TemporaryDirectory(dir=scratch) as temp:
        program = Path(temp) / 'defect_cylinders'
        subprocess.run(['cc', '-O2', '-std=c11', str(util / 'defect_cylinders.c'),
                        '-o', str(program)], check=True, capture_output=True, text=True)
        for H, d in ((11, 2047), (13, 8191), (16, 21845), (15, 4681), (12, 3949)):
            for n in range(4):
                proc = subprocess.run([str(program), str(H), str(d), str(n), '4'],
                                      check=True, capture_output=True, text=True)
                need('partition=ok' in proc.stdout and 'ovf=0' in proc.stdout, "finite partition")
                need(sorted(parse(proc.stdout.splitlines())) == sorted(brute(H, d, n)),
                     "independent complete event-list agreement")
                count += 1
        rejected = subprocess.run([str(program), '5', '3949', '0', '4'],
                                  capture_output=True, text=True, check=False)
        need(rejected.returncode == 2 and 'high letter in recursion' in rejected.stderr,
             "an unsupported low threshold fails closed")
    for H, d in ((5, 3949), (6, 4933), (7, 26777), (4, 1001), (5, 8191), (3, 605), (6, 2047)):
        for n in range(4):
            for _, _, ell, previous, s, word in brute(H, d, n):
                need(previous == sum(a > 1 for a in word[:-1]), "exact preceding defect count")
                den, num = 5**(previous + 1), 8**(previous + 1)
                need((1 << ((ell - 1) * den)) < d**num, "integer relaxed terminal bound")
                if 3 * s >= d:
                    need((1 << ((ell - 1) * den)) < 3**den * d**(num - den),
                         "integer relaxed eligible bound")
                events += 1
    d, seed = 524287, 112905
    Z = d - seed
    states = [Z]
    for _ in range(6):
        r = v2(Z)
        odd = Z >> r
        delta = v2(3**r * odd - d)
        Z = (3**r * odd + ((1 << delta) - 1) * d) // (1 << delta)
        states.append(Z)
    need(states == [411382, 570680, 1225166, 1181018, 680192, 8978432, 2948962532],
         "exact reaching path of growth counterexample")
    need(states[-1]**5 > states[-3]**8, "two-step 8/5 state-growth claim is false")
    for H in (5, 11, 17, 23, 29, 35):
        B, d = 1 << H, (1 << H) - 1
        seed = (B - 5) // 9
        need(seed % 2 == 1 and 0 < 3 * seed < d and 9 * seed == B - 5, "actual-height seed")
        raw = 3 * seed - d
        need(v2(raw) == 1 and 3 * (raw // 2) - d == -(1 << (H + 1)),
             "exact two-letter small reset")
    return dict(partitions=count, bound_events=events, actual_height_resets=6)
