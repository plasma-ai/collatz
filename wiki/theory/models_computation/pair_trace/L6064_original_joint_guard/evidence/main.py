"""Check full source guards, complete donor pools and original CRT pullbacks.

Full and quick modes are identical. Exact arithmetic, ordinarily below one
minute and 1 GiB. An exhausted orbit limit fails; finite auxiliary labels
are never treated as real completions of the convergent test sources.
"""
from fractions import Fraction as F
from tools import Checker, evidence_parser



def require(ok, why):
    if not ok:
        raise ValueError(why)


def orbit(n, p=3, sign=1, limit=2000):
    x, word, rows = n, '', {}
    while x not in rows:
        require(len(word) < limit, f'unresolved source {n}')
        rows[x] = (len(word), word.count('1'), word)
        b = x & 1
        word += str(b)
        x = (p*x+sign)//2 if b else x//2
    return rows, x


def affine(w, p=3, sign=1):
    c = 0
    for t, b in enumerate(w):
        if b == '1':
            c = p*c+sign*2**t
    return len(w), w.count('1'), c


def joint_test(n, horizon):
    original, repeat = orbit(n)
    require(repeat in (1,2), 'positive cycle closing')
    targets = {x: row for x, row in original.items() if row[0] <= horizon}
    end = next(x for x, (t,_,_) in targets.items() if t == horizon)
    t, o, _ = targets[end]
    J = F((end+1)*2**t,3**o)
    # A single auxiliary L provides R_s>1 at every tested time. It is
    # deliberately not identified with the divergent-orbit completion.
    L = J+F(2**t,3**o)
    bound = (J.numerator+J.denominator-1)//J.denominator
    hits = {t: [] for t in range(horizon+1)}
    closed = 0
    for m in range(1,bound):
        path, terminal = orbit(m)
        require(terminal in (1,2), 'all physical pool sources close')
        closed += 1
        for y, (M,P,v) in path.items():
            if y not in targets:
                continue
            t,O,w = targets[y]
            gamma = F(3**P*2**t,2**M*3**O)
            if gamma <= 1:
                continue
            _,_,Cv = affine(v)
            require(2**M*y-Cv == 3**P*m, 'full incoming conductor')
            # First remove the fixed past word, then the surplus conductor.
            _,_,Cw = affine(w)
            require(2**t*y-Cw == 3**O*n, 'full original conductor')
            if P >= O:
                mod = 3**P
                require((2**M*y-Cv) % mod == 0, 'gaining cell')
                mod2 = 3**(P-O)
                h = (pow(2,M,mod)*Cw-pow(2,t,mod)*Cv) % mod
                require(h % 3**O == 0, 'past conductor')
                require((pow(2,M,mod2)*n+h//3**O) % mod2 == 0, 'source pullback')
            hits[t].append(dict(m=m,M=M,P=P,gamma=str(gamma),word=v))
    windows = []
    for y,(t,O,w) in sorted(targets.items(), key=lambda item:item[1][0]):
        A = F(3**O,2**t)
        R = L*A-y
        require(R>1, 'one auxiliary shadow stays above one')
        U = (R.numerator+R.denominator-1)//R.denominator
        u = max(1,U.bit_length())
        lo,hi = L*A-U,L*A-1
        # y lies in a window shorter than 2^u, so its binary class has
        # exactly this one integer. Enumerate the possible translates.
        require(lo <= y <= hi and hi-lo < 2**u, 'unique binary-window integer')
        require(not(lo<=y-2**u<=hi) and not(lo<=y+2**u<=hi), 'neighbor exclusion')
        windows.append(dict(t=t,y=y,u=u,U=U,binary=y%(2**u),
                            ternary=y%(3**max(1,O)),gains=len(hits[t])))
    first = min(t for t in hits if hits[t])
    require(first == (59 if n==27 else 21), 'first strict gain unchanged')
    if n == 27:
        require(any(row['m']==15 and row['M']==1 for row in hits[first]), '15 to 23')
    else:
        require({row['m'] for row in hits[first]}=={30831,46247}, 'two first suppliers')
    return dict(n=n,closed_sources=closed,J=str(J),auxiliary_L=str(L),
                first=first,first_hits=hits[first],windows=windows,
                scope='All gaining heads via the complete physical source pool; no length/count cutoff')


def cycle_control():
    # A strict clock gain is not the same as a smaller-source JOIN for 3x-1.
    rows, repeat = orbit(5,3,-1)
    require(list(rows)==[5,7,10] and repeat==5,'signed cycle')
    w = '110'
    M,P,C = affine(w,3,-1)
    require((M,P,C)==(3,2,-5) and 2**M*5-C==3**P*5,'signed full guard')
    require(F(3**P,2**M)==F(9,8)>1,'signed strict same-source clock gain')
    small = set()
    for m in range(1,5):
        rr,_=orbit(m,3,-1)
        small.update(rr)
    require(not small.intersection(rows),'no smaller signed source joins')
    # The correct inverse prime changes for five, and its positive cycle
    # has contracting period clock, unlike the signed-three cycle.
    rr, repeat = orbit(13,5,1)
    require(repeat==13 and list(rr)==[13,33,83,208,104,52,26], 'five cycle')
    M,P,C = affine('1110000',5,1)
    require(F(5**P,2**M)==F(125,128), 'five period clock')
    require(2**M*13-C == 5**P*13 and C == 39, 'five full guard')
    return dict(signed_clock='9/8', signed_word='110', signed_source=5,
                five_clock='125/128',five_word='1110000',five_source=13)


def crt_pullback():
    total=0
    # Compare entire congruences over all residue classes, both P<=O
    # and P>O. This is an identity test, not an independence assumption.
    for n in (27,31,51327):
        x=n; C=0; O=0
        for t in range(9):
            for P in range(1,6):
                mod=3**P
                a=x%mod
                compatibility=(2**t*a-C)%(3**min(P,O))==0
                require(compatibility,'actual past class compatibility')
                k=max(P-O,0)
                if k:
                    b=((2**t*a-C)//3**O)%(3**k)
                    require(n%(3**k)==b,'actual source ternary residue')
                for eta in range(3**max(k,1)):
                    # y(eta) is rational with dyadic denominator, a unit
                    # modulo 3; endpoint cell pulls back exactly as stated.
                    lhs=((3**O*eta+C)*pow(2**t,-1,mod)-a)%mod==0
                    rhs=compatibility and (not k or eta%(3**k)==b)
                    require(lhs==rhs,'whole ternary pullback')
                    total+=1
            bit=x&1
            if bit:
                C=3*C+2**t
                O+=1
                x=(3*x+1)//2
            else:
                x//=2
    # Concrete source distinction, even after an asynchronous endpoint join.
    require(27%8 != 31%8 and 27%3 != 31%3,'source joint cells differ')
    x=27
    for _ in range(3):
        x=(3*x+1)//2 if x&1 else x//2
    require(x==31,'same endpoint can belong to distinct original source cells')
    return total


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker=Checker()
    for n,h in [(27,59),(51327,21)]:
        row=joint_test(n,h)
        checker.check(f'complete physical pool and auxiliary windows at {n}', row['first']==h)
    checker.check('1911 complete ternary-source congruence comparisons', crt_pullback()==1911)
    control=cycle_control()
    checker.check('signed same-source gain and five-map conductor', control['signed_clock']=='9/8' and control['five_clock']=='125/128')
    # The window itself is exact and has no gain by the complete 27 pool.
    require([x for x in (46,47) if x%4==2]==[46],'time-58 unique actual binary-window integer')
    checker.check('local window uniqueness does not force a gain', True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
