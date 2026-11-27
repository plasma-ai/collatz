"""Exact finite checks of full-unit transport and proposed payment repairs.

Python integers and Fraction; all inputs embedded, no external data or output.
Expected runtime: a few seconds. Run from the repository root with
uv run --no-sync python -O and this file's repository-relative path.
The infinite claims use the research page's proofs, not a finite reduction.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def step(x):
    return (3*x+1)//2 if x & 1 else x//2


def val(x, prime):
    if x <= 0:
        raise ValueError("nonpositive valuation argument")
    count = 0
    while x % prime == 0:
        count += 1
        x //= prime
    return count


def unit(x):
    a, b = val(x+1,2), val(x+1,3)
    return a, b, (x+1)//(2**a*3**b)


def run_end(x):
    a = val(x+1,2)
    return 3**a*(x+1)//2**a


def score2(x,y,d):
    r = val(x+1,2)-val(y+1,2)
    return 2*d*d+2*d*r+r*r


def annulus(check):
    pos = {m:m for m in range(1,33)}
    odds = {m:0 for m in pos}
    active = set(range(17,33))
    energy, removal, coal = [], [], []
    for t in range(61):
        z = Fraction(sum(score2(pos[m-1],pos[m],odds[m-1]-odds[m])
                         for m in active),32)
        energy.append(z)
        newpos = {m:step(x) for m,x in pos.items()}
        newodds = {m:odds[m]+(x&1) for m,x in pos.items()}
        signed2 = descent2 = coalescence2 = 0
        newactive = set()
        for m in active:
            q0 = score2(pos[m-1],pos[m],odds[m-1]-odds[m])
            q1 = score2(newpos[m-1],newpos[m],newodds[m-1]-newodds[m])
            signed2 += q1-q0
            if newpos[m] < m:
                descent2 += q1
            elif any(newpos[k] == newpos[m] for k in range(1,m)):
                coalescence2 += q1
            else:
                newactive.add(m)
        nextz = Fraction(sum(score2(newpos[m-1],newpos[m],
                                   newodds[m-1]-newodds[m])
                             for m in newactive),32)
        check.check(f"signed original-weight identity {t}",
                    nextz-z == Fraction(signed2-descent2-coalescence2,32))
        removal.append(Fraction(descent2,32))
        coal.append(Fraction(coalescence2,32))
        if t == 29:
            check.check("jump survivors", active == {27,31})
        pos,odds,active = newpos,newodds,newactive
    check.check("jump and prior credit",
                energy[29] == Fraction(241,32)
                and energy[30] == Fraction(363,32)
                and sum(removal[:29]) == Fraction(81,32)
                and energy[30]-energy[29]-sum(removal[:29]) == Fraction(41,32))
    check.check("later removal and no coalescence",
                removal[55] == Fraction(185,32)
                and removal[58] == Fraction(225,32)
                and not any(coal) and energy[60] == 0)


def critical_cage(length,check):
    odd_count, power, two, intercept = 0,1,1,0
    word = []
    for t in range(1,length+1):
        bit = int(power < 2*two)
        word.append(bit)
        if bit:
            odd_count += 1
            power *= 3
            intercept = 3*intercept+two
        two *= 2
    residue = -intercept*pow(power,-1,two) % two
    m = length*two+residue
    x = m
    for t,bit in enumerate(word,1):
        check.check(f"critical parity {length} {t}", x % 2 == bit)
        x = step(x)
        check.check(f"critical cage {length} {t}", m < x < 3*m)
    print("threefold cage length",length,"input bits",m.bit_length())


def tail_residues(length, sign):
    """N=4 multiplier-majorant words: (13/4)^A_j > 2^j."""
    frontier = [(0, 1, 0, 0)]
    for j in range(length):
        new = []
        for _, power, intercept, odds in frontier:
            for bit in (0, 1):
                aa = odds+bit
                if 13**aa <= 2**(j+1+2*aa):
                    continue
                pp = power*(3 if bit else 1)
                bb = 3*intercept+sign*2**j if bit else intercept
                residue = -bb*pow(pp, -1, 2**(j+1)) % 2**(j+1)
                new.append((residue, pp, bb, aa))
        frontier = new
    return {r for r, _, _, _ in frontier}


def tail_orientation(check):
    check.check("tail model decay constants", 13**7 < 2**26 and 6**12 < 7**7*5**5)
    for t in range(3, 17):
        q = 2**t
        positive = tail_residues(t, 1)
        negative = tail_residues(t, -1)
        check.check(f"tail reflection {t}", negative == {(-r) % q for r in positive})
        check.check(f"tail control seed {t}", 5 in negative and q-5 in positive)
        for lag in (0, 1, 2, 3, 5, q//4):
            cpos = sum((r+lag) % q in positive for r in positive)
            cneg = sum((r+lag) % q in negative for r in negative)
            check.check(f"tail autocorrelation {t} {lag}", cpos == cneg)
        if t == 16:
            check.check("tail oriented annulus at 16",
                        len(positive) == 3815
                        and not positive.intersection(range(5, 9))
                        and negative.intersection(range(5, 9)) == {5})
            bound = Fraction(8*22*4**2*len(positive)*8*9, 7*q*q)
            check.check("eight frequency pairs cannot supply orientation",
                        bound == Fraction(53955, 2097152) and bound < Fraction(1, 32))
    x, odds = 5, 0
    for t in range(1, 241):
        odds += x & 1
        x = (3*x-1)//2 if x & 1 else x//2
        check.check(f"tail cycle prefix {t}", x >= 5 and 13**odds > 2**(t+2*odds))
    check.check("tail exact cycle closure", x == 5 and odds == 160)


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    check = Checker(quiet=True)
    for x in range(1,20001):
        a,b,u = unit(x)
        if x & 1:
            predicted = (a-1,b+1,u)
        else:
            z = 3**b*u+1
            h,e = val(z,2),val(z,3)
            predicted = (h-1,e,z//(2**h*3**e))
        check.check(f"unit transport {x}", unit(step(x)) == predicted)
    for j in (5,10,20,40,80):
        q = 1 if j & 1 else 5
        y = q*2**j-1
        m = (4*y-1)//3
        check.check(f"two-step correction obstruction {j}",
                    3*m == 4*y-1 and m % 4 == 1 and step(m)>m
                    and step(step(m)) == y < m
                    and val(m+1,2) == 1 and val(y+1,2) == j
                    and run_end(m)<run_end(y) and m+1 < (y+1)**j)
    m = 2**32-5
    x,odds = m,0
    for t in range(1,44):
        odds += x & 1
        x = step(x)
        check.check(f"active family first descent {t}",
                    x >= m if t<43 else x<m)
    check.check("active family positive tax and negative correction",
                2*odds-43 == 11 and x == 3723436271
                and run_end(m)<run_end(x))
    x,odds = 47,0
    for t in range(1,55):
        odds += x & 1
        x = step(x)
        check.check(f"cubic exploratory witness first descent {t}",
                    x >= 47 if t<54 else x==46)
    check.check("cubic exploratory witness count",odds == 34)
    annulus(check)
    for m in range(2,10001):
        x = m
        escaped = False
        for _ in range(5):
            x = step(x)
            if x < m or 2*x > 5*m:
                escaped = True
                break
        check.check(f"five-step exit {m}",escaped)
    for length in (8,65,485,24727):
        critical_cage(length,check)
    tail_orientation(check)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
