"""Exact finite lifts, denominator growth and period grouping for a false cumulative-height charge."""
from fractions import Fraction as F
import json
from pathlib import Path

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
HERE = Path(__file__).resolve().parent
AREA = HERE.parent.parent
A0, DA = 121033243190, 125524238436
N0, DN = 181549864782, 188286357654


def need(name, condition):
    if not CHECKER.check(name, condition):
        raise ValueError(name)


def native(y, cap, c0=-10):
    z, o, c = (y + c0) % (1 << (cap + 8)), 0, c0
    rows, word = [(o, c)], []
    for t in range(cap):
        b = z & 1
        word.append(b)
        if b:
            o, c, z = o + 1, 3*c + 2**t, (3*z + 1)//2
        else:
            z //= 2
        rows.append((o, c))
    return rows, word


def originals():
    path = AREA / 'L10002_center_exit_mergers/evidence/assets/originals.json'
    return json.loads(path.read_text())


def v2(n):
    if not n:
        raise ValueError('v2 of zero: insufficient precision or false nonzero hypothesis')
    return (n & -n).bit_length() - 1


def first_meeting(y, rows, cap, mod):
    best = None
    for d in range(-cap, cap + 1):
        z, p, c = (pow(3, d, mod)*y - 1) % mod, 0, -1
        for t in range((best[0] if best else cap + 1)):
            if rows[t] == (d+p, c):
                best = (t, d)
                break
            if z & 1:
                p, c, z = p+1, 3*c+2**t, (3*z+1)//2
            else:
                z //= 2
    return best


def lift(word):
    o,c=0,-10
    for t,b in enumerate(word):
        if b=='O':
            o,c=o+1,3*c+2**t
    length=len(word)
    mod=1 << (length+1)
    target=(2**length-c)*pow(3**o,-1,mod)%mod
    need('lift admissible residue', target%16==9)
    j=0
    for r in range(4,length+1):
        modulus=1 << (r+1)
        if pow(3,A0+DA*j,modulus)!=target%modulus:
            j+=1 << (r-4)
        need('unique binary lift bit', pow(3,A0+DA*j,modulus)==target%modulus)
    a=A0+DA*j
    rows,bits=native(pow(3,a,1 << (length+9)),length+1)
    need('fixed positive original prefix and endpoint', bits==[int(b=='O') for b in word]+[1])
    need('least-lift exponent bound', j<2**(length-3) and a<2**(length+34))
    need('entire prefix blocked', all(c < -2**t for t,(_,c) in enumerate(rows)))
    return a,rows


def chain(word,rows):
    s,entries=0,[]
    while s<len(word):
        while s<len(word) and word[s]=='E':
            s+=1
        if s==len(word):
            break
        k=0
        while s+k<len(word) and word[s+k]=='O':
            k+=1
        if s+k==len(word):
            break
        o,c=rows[s]
        r=-F(3**k-2**k,3**k-2**(k+1))
        z=(2**s*r-c)/3**o
        e=s
        while e<len(word) and word[e]==('O' if (e-s)%(k+1)<k else 'E'):
            e+=1
        if e==len(word):
            break
        entries.append((s,k,e,o,z))
        s=e
    return entries


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    need('exact grouped E-sum', F(16,81)*F(172,243)/(1-F(128,243))==F(2752,9315)<9)
    block='OOEOOOE'
    phases=[-F(287,115)]
    for b in block:
        x=phases[-1]
        phases.append((3*x+1)/2 if b=='O' else x/2)
    need('grouped physical cycle', phases[-1]==phases[0])
    need('exact three physical phases', [phases[p] for p in (5,1,4)]==[-F(421,115),-F(373,115),-F(319,115)])
    grouped=F(81083,9315)
    need('grouped pullback', (16*phases[0]+745)/81==grouped)
    need('grouped logarithmic constant', F(11,10)*10**9*F(10987,10000)*12<2**34)
    need('log grouped height below 12', F(2718,1000)**12>81083)
    for m in (4,8,16,32,64,128):
        word='OOOO'+block*m
        a,rows=lift(word)
        entries=chain(word,rows)
        need('initial center schedule', [(s,k,e) for s,k,e,o,z in entries[:2]]==[(0,6,10),(11,2,16)])
        M=(m-2)//2
        denominator_exponents=0
        for r in range(M):
            for shift,k,delta,odd_shift in ((16,1,3,13),(19,1,3,15),(22,2,8,17)):
                s=shift+14*r
                entry=next(e for e in entries if e[0]==s)
                need('periodic center schedule', entry[:4]==(s,k,s+delta,odd_shift+10*r))
                need('no ternary cancellation', entry[4].denominator==3**entry[3])
                denominator_exponents+=entry[3]
        need('quadratic denominator sum', denominator_exponents==15*M*M+30*M)
        need('linear exponent-height bound', a<2**(14*M+52))
        need('grouped native prefix', (grouped.denominator*pow(3,a,1 << len(word))-grouped.numerator)%(1 << len(word))==0)
        product=1
        for s,k,e,o,z in entries:
            product*=max(abs(z.numerator),z.denominator)
        if m==128:
            need('largest panel exact ratio', len(entries)==191 and a.bit_length()==934 and product>a**104)
        print(f'm={m}: exponent bits={a.bit_length()} completed centers={len(entries)}')
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
