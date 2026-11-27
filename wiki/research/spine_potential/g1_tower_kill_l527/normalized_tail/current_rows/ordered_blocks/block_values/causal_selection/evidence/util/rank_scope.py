"""The contacted potential stops before real image rank drops."""
from flint import fmpq, fmpq_mat
from common import check


def full_source(seed, count):
    x = seed
    total_gap = 0
    source = []
    for m in range(count):
        if m:
            check(x % 2 == 1, 'source ordinal starts at an actual odd step')
            x = (3*x+1)//2
        gap = 0
        while x % 2 == 0:
            x //= 2
            gap += 1
        source.append(2**total_gap*(2**gap-1))
        total_gap += gap
    return source


def run():
    out = []
    for seed, n, expected, ending in ((255,16,15,'rank_two'),
                                     (255,24,15,'rank_drop'),
                                     (27,56,41,'rank_drop')):
        f = full_source(seed, 2*n+2)
        cumulative = fmpq(0)
        values = []
        for m in range(n+1):
            cumulative += fmpq(f[m]*2**m, 3**m)
            values.append([1, cumulative])
        T = fmpq_mat(values)
        C = fmpq_mat([[int(i==j) for j in range(n+1)] for i in range(n+1)])
        check((T.transpose()*C*T).det() != 0, 'initial rank two')
        completed = 0
        actual_ending = 'rank_two'
        for j in range(1, n):
            h = fmpq_mat([[fmpq(f[m+j], 2**(n-m)*3**m)] for m in range(n+1)])
            Ch = C*h
            size = (h.transpose()*Ch)[0,0]
            if not size:
                continue
            candidate = C-Ch*Ch.transpose()/size
            if (T.transpose()*candidate*T).det() == 0:
                actual_ending = 'rank_drop'
                break
            C = candidate
            completed += 1
        check((completed, actual_ending) == (expected, ending), 'exact contact rank scope')
        out.append(dict(seed=seed, n=n, completed=completed, ending=actual_ending))
    return out
