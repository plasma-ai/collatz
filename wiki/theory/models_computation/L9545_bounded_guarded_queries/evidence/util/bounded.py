"""Exact paired periodic batching and bounded monotone graph queries."""
from bisect import bisect_left, bisect_right
from dataclasses import dataclass
from pathlib import Path
import sys
from gmpy2 import mpz

sys.path.insert(0, str(Path(__file__).resolve().parents[3] /
    "L9541_exact_guarded_composition_certificates" / "evidence" / "util"))
from hf_native import classes, require


@dataclass(frozen=True)
class Node:
    name: str
    word: str
    p: int
    q: int
    left: object = None
    right: object = None


A = Node("A", "A", 2, 3)
B = Node("B", "B", 4, 3)


def join(u, v, name=None):
    return Node(name or f"({u.name}{v.name})", u.word+v.word, u.p*v.p, u.q*v.q, u, v)


def power(u, j):
    require(j >= 1)
    if j == 1:
        return u
    a = power(u, j//2)
    aa = join(a, a, f"{u.name}^{2*(j//2)}")
    return aa if j % 2 == 0 else join(aa, u, f"{u.name}^{j}")


def standards():
    out = [A, B]
    for n, a in enumerate([1, 2, 2, 3, 1, 5, 2, 23], 2):
        out.append(join(power(out[-1], a), out[-2], f"S{n}"))
    return out


def replay(word, x):
    for c in word:
        if c == "A":
            require(x % 3 == 0, (word, x, "failed A guard"))
            x = 2*x//3
        elif c == "B":
            x = (4*x+1)//3
        else:
            raise ValueError("unknown letter")
    return x


class PhaseIndex:
    """First ranked row whose marked phase lies in a rotated target set."""
    def __init__(self, ranks, phases, target, modulus, block=32):
        self.ranks, self.phases = ranks, phases
        self.modulus, self.block = modulus, block
        self.mask = (mpz(1) << modulus)-1
        self.target = sum((mpz(1) << x for x in target), mpz(0))
        groups = (len(ranks)+block-1)//block
        self.size = 1 << (groups-1).bit_length()
        self.tree = [mpz(0)] * (2*self.size)
        for i, phase in enumerate(phases):
            self.tree[self.size+i//block] |= mpz(1) << phase
        for i in range(self.size-1, 0, -1):
            self.tree[i] = self.tree[2*i] | self.tree[2*i+1]
        self.phase_queries = 0

    def first(self, rank, translation):
        self.phase_queries += 1
        t = translation % self.modulus
        target = ((self.target >> t) | (self.target << (self.modulus-t))) & self.mask
        start = bisect_left(self.ranks, rank)
        if start == len(self.ranks):
            return None
        group = start//self.block

        todo = [(1, 0, self.size)]
        while todo:
            node, lo, hi = todo.pop()
            if hi <= group or not self.tree[node] & target:
                continue
            if hi-lo == 1:
                for i in range(max(start, lo*self.block), min(len(self.ranks), hi*self.block)):
                    if (target >> self.phases[i]) & 1:
                        return i
                continue
            middle = (lo+hi)//2
            todo.extend([(2*node+1, middle, hi), (2*node, lo, middle)])
        return None


class PairIndex:
    def __init__(self, u, v):
        self.u, self.v = u, v
        pu, qu, left = classes(u.word, "g")
        pv, qv, right = classes(v.word, "g")
        self.left = sorted(left)
        self.right = sorted(right, key=lambda a: a[1])
        self.left_by_image = {b: a for a,b in left}
        self.right_by_source = dict(right)
        inv = pow(pu, -1, qv)
        self.src = PhaseIndex([a for a,b in self.left], [inv*b % qv for a,b in self.left],
                              {inv*a % qv for a,b in right}, qv)
        inv = pow(qv, -1, pu)
        self.img = PhaseIndex([b for a,b in self.right], [inv*a % pu for a,b in self.right],
                              {inv*b % pu for a,b in left}, pu)
        self.queries = 0
        self.phase_advances = 0

    def ask(self, mode, x):
        self.queries += 1
        u, v = self.u, self.v
        if mode == "source":
            t, r = divmod(x, u.q)
            while True:
                at = self.src.first(r, t)
                if at is not None:
                    a, b = self.left[at]
                    middle = b+u.p*t
                    z, rem = divmod(middle, v.q)
                    return a+u.q*t, self.right_by_source[rem]+v.p*z
                t, r = t+1, 0
                self.phase_advances += 1
        t, r = divmod(x, v.p)
        while True:
            at = self.img.first(r, t)
            if at is not None:
                a, b = self.right[at]
                middle = a+v.q*t
                z, rem = divmod(middle, u.p)
                return self.left_by_image[rem]+u.q*z, b+v.p*t
            t, r = t+1, 0
            self.phase_advances += 1


def upper(w, mode, x):
    if mode == "source":
        for c in w.word:
            x = 2*x//3 if c == "A" else (4*x+1)//3
    else:
        for c in reversed(w.word):
            x = 3*x//2 if c == "A" else (3*x+1)//4
    return x


class Exhausted(Exception):
    pass


class Bounded:
    def __init__(self, pair, cap=100000, jumpcap=1000000):
        self.pair, self.cap, self.jumpcap = pair, cap, jumpcap
        self.calls = self.jumps = self.hole_hits = 0
        self.holes = {}
        self.by_length = {}
        self.tables = {}
        for w in [pair.u, pair.v]:
            p, q, rows = classes(w.word, "g")
            rows.sort()
            self.tables[w.word] = (rows, [a for a,b in rows], [b for a,b in rows])

    def exclude(self, w, mode, lo, hi):
        if hi < lo:
            return
        # Retain absolute coordinates: no unattached translate is imported.
        starts, ends = self.holes.setdefault((w.word, mode), ([], []))
        i = bisect_left(starts, lo)
        if i and ends[i-1]+1 >= lo:
            i -= 1
            lo = starts[i]
            hi = max(hi, ends[i])
        j = bisect_right(starts, hi+1)
        while j < len(starts) and starts[j] <= hi+1:
            hi = max(hi, ends[j])
            j += 1
        if j > i:
            hi = max(hi, max(ends[i:j]))
        starts[i:j], ends[i:j] = [lo], [hi]

    def seek(self, w, mode, lo, hi):
        original_lo = lo
        starts, ends = self.holes.get((w.word, mode), ([], []))
        at = bisect_right(starts, lo)-1
        if at >= 0 and ends[at] >= lo:
            self.hole_hits += 1
            lo = ends[at]+1
        if lo > hi:
            return None
        self.calls += 1
        if self.calls > self.cap or self.jumps > self.jumpcap:
            raise Exhausted
        self.by_length[len(w.word)] = self.by_length.get(len(w.word), 0)+1
        ans = self._seek(w, mode, lo, hi)
        self.exclude(w, mode, original_lo,
                     hi if ans is None else ans[0 if mode == "source" else 1]-1)
        return ans

    def _seek(self, w, mode, lo, hi):
        answer = None
        if w.word == self.pair.u.word+self.pair.v.word:
            answer = self.pair.ask(mode, lo)
        elif w.word in self.tables:
            rows, sources, images = self.tables[w.word]
            period = w.q if mode == "source" else w.p
            t, r = divmod(lo, period)
            at = bisect_left(sources if mode == "source" else images, r)
            if at == len(rows):
                at, t = 0, t+1
            a, b = rows[at]
            answer = a+w.q*t, b+w.p*t
        elif len(w.word) == 1:
            if w.word == "A":
                a = 3*((lo+2)//3) if mode == "source" else 3*((lo+1)//2)
                answer = a, 2*a//3
            elif mode == "source":
                answer = lo, (4*lo+1)//3
            else:
                b = lo+(lo % 4 == 2)
                answer = (3*b+2)//4, b
        if answer is not None:
            return answer if answer[0 if mode == "source" else 1] <= hi else None
        u, v = w.left, w.right
        if mode == "source":
            first = self.seek(u, mode, lo, hi)
            if first is None:
                return None
            a, b = first
            ceiling = upper(u, "source", hi)
            while True:
                second = self.seek(v, "source", b, ceiling)
                if second is None:
                    return None
                c, d = second
                if b == c:
                    return a, d
                self.jumps += 1
                first = self.seek(u, "image", c, ceiling)
                if first is None or first[0] > hi:
                    return None
                a, b = first
        second = self.seek(v, mode, lo, hi)
        if second is None:
            return None
        c, d = second
        ceiling = upper(v, "image", hi)
        while True:
            first = self.seek(u, "image", c, ceiling)
            if first is None:
                return None
            a, b = first
            if b == c:
                return a, d
            self.jumps += 1
            second = self.seek(v, "source", b, ceiling)
            if second is None or second[1] > hi:
                return None
            c, d = second


def pair_reference(pair, mode, x):
    # Independent row-by-row modular successor, with no bit masks.
    u, v = pair.u, pair.v
    best = None
    if mode == "source":
        inv = pow(u.p, -1, v.q)
        target = sorted(inv*r % v.q for r in pair.right_by_source)
        for a,b in pair.left:
            t = -((a-x)//u.q)
            base = inv*b % v.q
            start = (base+t) % v.q
            at = bisect_left(target, start)
            t += (target[at] if at < len(target) else target[0]+v.q)-start
            middle = b+u.p*t
            z, r = divmod(middle, v.q)
            ans = a+u.q*t, pair.right_by_source[r]+v.p*z
            if best is None or ans[0] < best[0]:
                best = ans
    else:
        inv = pow(v.q, -1, u.p)
        target = sorted(inv*b % u.p for b in pair.left_by_image)
        for a,b in pair.right:
            t = -((b-x)//v.p)
            base = inv*a % u.p
            start = (base+t) % u.p
            at = bisect_left(target, start)
            t += (target[at] if at < len(target) else target[0]+u.p)-start
            middle = a+v.q*t
            z, r = divmod(middle, u.p)
            ans = pair.left_by_image[r]+u.q*z, b+v.p*t
            if best is None or ans[1] < best[1]:
                best = ans
    return best
