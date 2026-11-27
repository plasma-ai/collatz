"""Exact reservoir, parameter, stopped-window and original-annulus certificates.

Full check only; no external inputs, output files or bare assertions.
The infinite arguments remain author proofs in the owning research pages.
"""

from fractions import Fraction as F

from tools import Checker, evidence_parser
from util.descent_payments import run as check_descent_payments


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    def require(ok, label):
        check.check(str(label), ok)


    def step(x):
        return (3*x+1)//2 if x & 1 else x//2


    def a(x):
        z = abs(x+1)
        require(z != 0, "valuation pole")
        return (z & -z).bit_length()-1


    def cycle_values(x, observable):
        where, values, states = {}, [], []
        for _ in range(3000):
            if x in where:
                return values, where[x], states
            require(x != -1, "unexpected pole in finite cycle witness")
            where[x] = len(values)
            states.append(x)
            values.append(observable(x))
            x = step(x)
        raise ValueError("finite cycle witness limit exhausted")


    def series(x, theta, observable):
        vals, start, _ = cycle_values(x, observable)
        pre = sum(theta**j*v for j,v in enumerate(vals[:start]))
        cyc = sum(theta**j*v for j,v in enumerate(vals[start:]))
        return pre + theta**start*cyc/(1-theta**(len(vals)-start))


    def odd_runs(x):
        out = []
        for j in range(1000):
            if x == 1:
                return out
            if j or x & 1:
                while x % 2 == 0:
                    x //= 2
                if x == 1:
                    return out
            length = 0
            while x & 1:
                length += 1
                x = step(x)
            out.append(length)
        raise ValueError("finite odd-run witness limit exhausted")


    for n, image in ((1817598,2072698),(1817599,2072699)):
        x = n
        for _ in range(22):
            x = step(x)
        require(x == image, "expanding return")
        before, after = odd_runs(n), odd_runs(image)
        size = max(len(before),len(after))
        diff = [(after[i] if i < len(after) else 1)
                - (before[i] if i < len(before) else 1) for i in range(size)]
        single = double = 0
        doubles = []
        for v in diff:
            single += v
            double += single
            doubles.append(double)
        require(max(doubles) <= 0 and min(doubles) < 0 and single < 0,
                "all-discount double-prefix certificate")
        print("run-clock certificate", n, "lengths",len(before),len(after),
              "max D",max(doubles),"terminal C,D",single,double)
        print("run difference coefficients", diff)


    def small_log_interval(z, terms=18):
        lower = 2*sum(z**(2*j+1)/F(2*j+1) for j in range(terms))
        upper = lower + 2*z**(2*terms+1)/F(2*terms+1)/(1-z*z)
        return lower, upper


    def log_interval(value):
        require(value > 0, "positive logarithm argument")
        exponent = 0
        while value < 1:
            value *= 2
            exponent -= 1
        while value >= 2:
            value /= 2
            exponent += 1
        low, high = small_log_interval((value-1)/(value+1))
        low2, high2 = small_log_interval(F(1,3))
        if exponent >= 0:
            return low+exponent*low2, high+exponent*high2
        return low+exponent*high2, high+exponent*low2


    theta = F(1,8)
    S = lambda x: series(x, theta, lambda z: 1 << a(z))
    ratios = {
        "a": S(1817598)/S(2072698),
        "b": S(1817599)/S(2072699),
        "p": S(-899)/S(-1199),
        "q": S(-898)/S(-1198),
        "v": F(16,9),
    }
    bounds = {key: log_interval(val) for key,val in ratios.items()}
    boxes = {"a":(F(399,100),F(401,100)), "b":(F(553,100),F(556,100)),
             "p":(F(6,1000),F(8,1000)), "q":(F(191,100),F(193,100)),
             "v":(F(57,100),F(58,100))}
    for key,(lo,hi) in bounds.items():
        require(boxes[key][0] < lo <= hi < boxes[key][1], ("log interval",key))
        print("log interval",key,float(lo),float(hi))
    al,ah = bounds["a"]
    bl,bh = bounds["b"]
    pl,ph = bounds["p"]
    ql,qh = bounds["q"]
    vl,vh = bounds["v"]
    r_lower = al*ql-bh*ph
    require(ql > ph and bl > ah and r_lower > 0, "positive eliminating weights")
    require(2*r_lower-vh*(bh-al) > 0, "strict dual contradiction margin")
    print("log-reservoir contradiction margin exceeds",float(2*r_lower-vh*(bh-al)))
    for z in (-79,-78):
        x=z
        for h in range(100):
            if x == -1:
                print("double-pole anchor",z,"hits -1 at",h)
                break
            x=step(x)
        else:
            raise ValueError("double-pole anchor did not hit -1")
    for z,expected in ((-18,F(2,3)),(-17,F(7,11))):
        vals,start,states = cycle_values(z,lambda x:x&1)
        freq=F(sum(vals[start:]),len(vals)-start)
        require(freq == expected, "two non-pole negative cycle frequencies")
        print("negative cycle",z,states[start:],"odd frequency",freq)


    def pair_states(x,y,steps):
        d, out = 0, []
        for j in range(steps+1):
            invariant = x-3**d*y if d >= 0 else 3**(-d)*x-y
            out.append((d,invariant))
            if j < steps:
                d += (x & 1)-(y & 1)
                x,y = step(x),step(y)
        return out,x,y


    reference,_,_ = pair_states(1817598,1817599,22)
    require(reference[0] == reference[-1] == (0,-1), "closed primitive-state path")
    require(reference[1] == (-1,-2), "common-odd state on expanding return")
    A, modulus, intercept = 3**14,2**22,10623730
    for z in (-8,-5,-3):
        rx,ry = F(modulus*z-intercept,A),F(modulus*z-intercept,A)+1
        for j in range(22):
            require(rx.denominator & 1 and ry.denominator & 1, "odd denominator")
            require(rx != -1 and ry != -1, "rational prefix avoids valuation pole")
            rx = (3*rx+1)/2 if rx.numerator & 1 else rx/2
            ry = (3*ry+1)/2 if ry.numerator & 1 else ry/2
        require((rx,ry) == (z,z+1), "rational anchors reach stated endpoints")
        for k in (32,64,128):
            b = ((intercept-modulus*z)*pow(modulus*2**k,-1,A)) % A
            if b == 0:
                b = A
            numerator = modulus*(2**k*b+z)-intercept
            require(numerator % A == 0, "integral inverse lift")
            n = numerator//A
            require(n > 0 and n % modulus == 1817598, "positive cylinder lift")
            states,x,y = pair_states(n,n+1,22)
            require(states == reference, "entire primitive-state path is unchanged")
            require((x,y) == (2**k*b+z,2**k*b+z+1), "inverse lift return")
    print("matrix-transport witnesses: three rational prefixes and nine positive lifts passed")

    for n,image in ((1817598,2072698),(1817599,2072699)):
        initial=series(n,F(1,2),a)
        frozen=series(image,F(1,2),a)
        scheduled=series(image,F(23,24),a)
        require(frozen < initial < scheduled, "scheduled-discount sign reversal")
        print("scheduled F change",n,float(scheduled-initial),
              "parameter cost",float(scheduled-frozen))

    x,y=6,7
    taus=[]
    for t in range(3):
        taus.append(t+min(x,y).bit_length())
        x,y=step(x),step(y)
    require(taus == [3,3,5], "skipped foresight index")
    print("foresight times for n=6:",taus)
    print("Finite arithmetic and rational enclosures completed; analytic implications require the retained written proofs.")

    check_descent_payments(check)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
