"""First test of literal forcing restoration on normalized binary source blocks."""
import json
from fractions import Fraction as F
from pathlib import Path

from .joint_windows import cycle, numerator, require

HERE = Path(__file__).resolve().parent.parent
CORPUS = HERE.parent.parent/'evidence/assets'


def test(word, c):
    require(set(word) <= {1,2}, 'binary source input')
    xs, _ = cycle(word, c)
    cuts = [i for i,e in enumerate(word) if e == 1]
    ts = [(cuts[(j+1)%len(cuts)]-i-1) % len(word) for j,i in enumerate(cuts)]
    us = []
    for j,i in enumerate(cuts):
        q = (xs[i]-c)//2
        require(xs[i]-c == 2*q and q % 2 == 1, 'height-one source cut')
        require(q % 3**ts[j-1] == 0, 'paid complete ternary removal')
        u = q//3**ts[j-1]
        require(u % 3 != 0 and u % 2 == 1, 'normalized cut is an odd ternary unit')
        us.append(u)
    rs = [ts[j-1]+1 for j in range(len(ts))]
    aa = [2*t+1 for t in ts]
    for j,u in enumerate(us):
        require(2**aa[j]*us[(j+1)%len(us)] == 3**rs[j]*u+c,
                'complete source-conditioned block law')
    require(sum(rs) == len(word) and sum(aa) == sum(word), 'full counts retained')
    d = 2**sum(word)-3**len(word)
    attempts = []
    for root in range(len(ts)):
        groups, R, A, chi = [], 0, 0, 0
        for off in range(len(ts)):
            j = (root+off) % len(ts)
            chi = 3**rs[j]*chi+2**A
            R += rs[j]
            A += aa[j]
            if A >= R:
                groups.append((R,A,chi))
                R = A = chi = 0
        backward_merges = 0
        if R:
            # A single predecessor need not pay the final deficit. Keep the
            # complete ordered tail until its accumulated count is payable.
            while A < R:
                require(groups, 'positive whole excess supplies a payable group')
                prevR,prevA,prevChi = groups.pop()
                chi = 3**R*prevChi+2**prevA*chi
                R += prevR
                A += prevA
                backward_merges += 1
            groups.append((R,A,chi))
        require(all(A >= R for R,A,_ in groups), 'every coalesced group can name a literal word')
        target = []
        for R,A,_ in groups:
            target += [1]*(R-1)+[A-R+1]
        require(len(target) == len(word) and sum(target) == sum(word), 'literal same-count target')
        require(sum(e > 1 for e in target) < sum(e > 1 for e in word), 'binary strict high-letter reduction')
        n = c*numerator(target)
        admitted = n % d == 0
        if admitted:
            ys, _ = cycle(target,c)
        attempts.append(dict(root=root, group_count=len(groups), backward_merges=backward_merges,
                             target_word=target, mu=sum(e>1 for e in target),
                             admitted=admitted, residue=n % d,
                             minimum=None if not admitted else min(ys)))
    return dict(word=word,c=c,source_blocks=len(ts),invalid_single_blocks=sum(a<r for a,r in zip(aa,rs)),
                nonliteral_single_blocks=sum(r>1 for r in rs),
                attempts=attempts,admitted=sum(row['admitted'] for row in attempts))


def main():
    guards = json.loads((CORPUS/'escape_flux_inputs.json').read_text())
    long = json.loads((HERE/'assets/scalar_rank_floor_witness.json').read_text())['long_near_return']['source_word']
    inputs = [('pole17',guards['pole17']['word'],guards['pole17']['c']),
              ('c14303',guards['failed_diagonal']['word'],guards['failed_diagonal']['c']),
              ('long306',long,2**sum(long)-3**len(long))]
    out = {}
    for name,w,c in inputs:
        row = test(w,c)
        out[name] = row
        print(name,'blocks',row['source_blocks'],'unpayable singleton counts',row['invalid_single_blocks'],
              'nonliteral singleton offsets',row['nonliteral_single_blocks'],
              'admitted',row['admitted'],'of',len(row['attempts']),
              'target mu',sorted(set(r['mu'] for r in row['attempts'])),flush=True)
    require([(key, row['source_blocks'], row['invalid_single_blocks'], row['nonliteral_single_blocks'], row['admitted']) for key, row in out.items()] == [('pole17',7,1,1,0),('c14303',7,2,4,0),('long306',127,41,78,127)], 'complete three-source restoration domains')
    require(max(item['backward_merges'] for row in out.values() for item in row['attempts']) == 2, 'multiple predecessor merges are needed')


if __name__ == '__main__':
    main()
