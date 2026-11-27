"""Exact finite signed-bank and midpoint checks on 164 retained native sources."""
import json
import sys
from collections import Counter
from math import gcd
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / 'output'
EVIDENCE = Path(__file__).resolve().parents[3] / 'native_traces/evidence'
sys.path.insert(0, str(EVIDENCE / 'util'))
from arithmetic import conductor, follow, literal, oddpart, step


def need(test, message):
    if not test:
        raise ValueError(message)


class Basins:
    def __init__(self, d):
        self.d = d
        self.cache = {}
        self.cycles = {}

    def follow(self, start):
        x = start
        seen, path = {}, []
        while x not in self.cache and x not in seen:
            need(x > 0 and x.bit_length() <= 256 and len(path) < 100000,
                 ('unclosed trajectory', self.d, start, len(path)))
            seen[x] = len(path)
            path.append(x)
            x = step(x, self.d)[0]
        if x in self.cache:
            key = self.cache[x]
        else:
            cyc = path[seen[x]:]
            key = min(cyc)
            p = cyc.index(key)
            cyc = cyc[p:] + cyc[:p]
            w = [step(y, self.d)[1] for y in cyc]
            need(literal(w, self.d) == cyc, 'cycle replay')
            q = conductor(w)
            need(q == self.d // gcd(key, self.d), 'full conductor')
            self.cycles[key] = dict(word=w, K=len(cyc), M=max(cyc),
                                    minimum=key, q=q)
        for y in path:
            self.cache[y] = key
        return self.cycles[key]


def seed_bank(xs, antipodal=False, old=False, differences=False):
    n = len(xs)
    out = {}
    for i in range(n):
        for j in ([ (i + n//2) % n ] if antipodal else range(n)):
            if i == j:
                continue
            for r in range(6):
                for sign in ((-1,) if differences else (1, -1)):
                    v = (xs[i] << r) + sign * xs[j]
                    if not v or (old and v < 0) or (old and r > 0 and sign == 1):
                        continue
                    out.setdefault(oddpart(abs(v)), (i, j, r, sign, v))
    return out


def run():
    BASE.mkdir(exist_ok=True)
    sources = json.loads((EVIDENCE / 'assets/plus_sources.json').read_text())
    counts = Counter()
    rows, clock_examples = [], []
    for src in sources:
        d, w = src['d'], src['word']
        xs = literal(w, d)
        n, t = len(xs), len(xs)//2
        rank = n, max(xs)
        need(conductor(w) == d, 'native source')
        b = Basins(d)
        retained = literal(src['target'], d)
        retained_q = conductor(src['target'])
        need((len(retained), max(retained)) < rank, 'retained lower-rank target')
        pi, pj = src['pair']
        need(oddpart(xs[pi]+xs[pj]) == src['seed'], 'retained source-pair expression')
        retained_return = follow(src['seed'], d)
        need(retained_return['transient'] == src['transient'], 'retained transient')
        need((retained_return['K'], retained_return['M']) ==
             (len(retained), max(retained)), 'retained target rank')
        need(min(literal(retained_return['word'],d)) == min(retained),
             'retained target cycle')
        counts['retained_same_conductor'] += retained_q == d
        flags = {}
        for name, bank in [('old', seed_bank(xs, True, True)),
                           ('corrected', seed_bank(xs, True))]:
            wins, same = [], []
            basins = Counter()
            for z, desc in sorted(bank.items()):
                c = b.follow(z)
                basins[(c['K'],c['M'],c['q'])] += 1
                if (c['K'], c['M']) < rank and c['minimum'] != d:
                    item = dict(seed=z, expression=desc, target=c)
                    wins.append(item)
                    if c['q'] == d:
                        same.append(item)
            flags[name] = dict(n=len(bank), lower=bool(wins),
                               same=bool(same), witness=same[:1] or wins[:1])
            if not wins:
                flags[name]['basins'] = [dict(K=k,M=m,q=q,seeds=count)
                                         for (k,m,q),count in sorted(basins.items())]
            counts[name+'_lower'] += bool(wins)
            counts[name+'_same'] += bool(same)
        row = dict(d=d, word=w, minimum=min(xs), M=max(xs),
                   retained_q=retained_q, retained_seed=src['seed'],
                   retained_pair=src['pair'], retained_return=retained_return,
                   flags=flags)
        # Exact midpoint rows and literal run lengths, no fitted horizon.
        lengths = []
        for i in range(t):
            j = i+t
            if w[i] == w[j]:
                m = (xs[i]+xs[j])//2
                m_next = (xs[(i+1)%n]+xs[(j+1)%n])//2
                need(m%2 == 1 and (3*m+d) == (m_next << w[i]), 'midpoint row')
                z_next, f = step(m, d)
                need(z_next == oddpart(m_next), 'normalized midpoint transition')
                counts['equal_exponent_rows'] += 1
                if f != w[i]:
                    counts['changed_midpoint_clock'] += 1
                    if len(clock_examples) < 3:
                        clock_examples.append(dict(d=d, word=w, i=i,
                            x=xs[i], y=xs[j], m=m, next=m_next,
                            source_clock=w[i], literal_clock=f, target=z_next))
            z = oddpart(xs[i]+xs[j])
            length = 0
            while length < n:
                phase = (i+length) % n
                other = (phase+t) % n
                expected = oddpart(xs[(phase+1)%n]+xs[(other+1)%n])
                zz = step(z,d)[0]
                if zz != expected:
                    break
                z = zz
                length += 1
            need(length < n, 'unexpected full midpoint semiconjugacy')
            lengths.append(length)
        row['max_midpoint_tracking'] = max(lengths)
        if not flags['old']['lower']:
            row['tracking_lengths'] = lengths
        rows.append(row)
    # The q0 test uses both absolute signs and exponents 0 through 5.
    d=2428309
    tests={
      'initial': [1,1,2,1,2,1,3,1,2,1,2,1,1,4,1],
      'claimed_terminal': [1,2,1,2,1,2,2,1,1,2,2,2,1,1,3],
    }
    terminals=[]
    for name,w in tests.items():
        xs=literal(w,d); b=Basins(d); bank=seed_bank(xs)
        lower={}
        for z,desc in bank.items():
            c=b.follow(z)
            if (c['K'],c['M']) < (len(w),max(xs)) and c['minimum'] != d:
                lower.setdefault(c['minimum'],dict(seed=z,expression=desc,target=c))
        terminals.append(dict(name=name, word=w, n=len(bank),
                              lower=list(lower.values()), cycles=len(b.cycles)))
    report=dict(counts=dict(counts),clock_examples=clock_examples,
                rows=rows,terminals=terminals)
    (BASE/'signed_pair_banks.json').write_text(json.dumps(report,indent=2)+'\n')
    return report
