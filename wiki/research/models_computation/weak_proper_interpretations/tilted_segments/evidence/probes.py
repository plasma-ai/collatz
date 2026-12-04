"""Tilted finite-segment interfaces and explicitly descriptive sampled probes."""
import argparse
import cmath
import json
import math
import random
from collections import Counter
from fractions import Fraction as F
from pathlib import Path



def inverse(v, a=3, c=1):
    x = y = o = 0
    pa = 1
    for t, bit in enumerate(v):
        b = bit ^ (y & 1)
        if b:
            x |= 1 << t
            y += pa
        if bit:
            y = (a*y+c)//2
            o += 1
            pa *= a
        else:
            y //= 2
    return x, o, y


def iterate(n, J, a=3, c=1):
    parity = []
    for _ in range(J):
        parity.append(n & 1)
        n = (a*n+c)//2 if n & 1 else n//2
    return parity, n


def exact_tests():
    checks = 0
    for a, c in ((3, 1), (3, -1), (5, 1)):
        for J in range(1, 10):
            for mask in range(1 << J):
                v = [(mask >> t) & 1 for t in range(J)]
                B, o, d = inverse(v, a, c)
                for m in (2, 5):
                    got, far = iterate((m << J)+B, J, a, c)
                    if not (got == v and far == a**o*m+d):
                        raise ValueError("exact interface check failed")
                    checks += 1
    # The largest common invariant subspace of ker(q) is zero:
    # R_0 swaps residues 1 and 2, R_1 takes residue 1 to 0.
    # q is square of residue-0 coordinate. Every basis vector is observable.
    observability = []
    for r in range(3):
        word = next(w for k in range(3) for w in range(1 << k)
                    if ((1 << k)*r+w) % 3 == 0)
        observability.append(word)
    hidden = []
    # v begins with 1 and all other parity bits zero: B chooses odd followed
    # by even steps, and d is always nonzero modulo 3.
    for J in range(1, 12):
        B, o, d = inverse([1]+[0]*(J-1))
        if not (o == 1 and d % 3 != 0):
            raise ValueError("exact interface check failed")
        for m in range(8, 16):
            n = 3*m+d
            if not (n % 3 != 0):
                raise ValueError("exact interface check failed")
        hidden.append(dict(J=J, B=B, d=d))
    # Exact arithmetic-window TV bounds, every possible actual offset at J<=5.
    worst_ratio = F(0)
    for J in range(1, 6):
        l = 10
        for mask in range(1 << J):
            B, o, d = inverse([(mask >> t) & 1 for t in range(J)])
            C = 3**o
            for k in (1, 2, 3):
                for t in range(l+C.bit_length()-k):
                    counts = Counter(((C*m+d) >> t) % (1 << k)
                                     for m in range(1 << l, 1 << (l+1)))
                    tv = sum(abs(F(counts[r], 1 << l)-F(1, 1 << k))
                             for r in range(1 << k))/2
                    if t+k <= l:
                        if not (tv == 0):
                            raise ValueError("exact interface check failed")
                    # Coarse safe bound from lattice counting per bin interval.
                    bound = F(C, 1 << t)+F(1 << (t+k+1), C*(1 << l))+F(1 << (k+1), 1 << l)
                    if not (tv <= bound):
                        raise ValueError("exact interface check failed")
                    worst_ratio = max(worst_ratio, tv/bound)
                    checks += 1
    return dict(exact_checks=checks, observability_words=observability,
                hidden_readout_segments=hidden, max_tv_bound_ratio=str(worst_ratio))


def samples(J, S, seed):
    rng = random.Random(seed)
    qs = (3, 5, 7, 9, 11, 13, 17, 31)
    out = dict(J=J, samples=S, seed=seed, ps={})
    for p in (.5, .65, .75, .9, .97):
        burn = 200 if p == .97 else 60
        per_sample = []
        blocks = [0]*256
        qblocks = {q: [0]*q for q in qs}
        # Residue-state reward statistics, a fixed actual leading 1, MSB first.
        rewards = {q: [] for q in qs}
        run_rewards = []
        for _ in range(S):
            v = [int(rng.random() < p) for _ in range(J)]
            x, o, _ = inverse(v)
            bits = [(x >> t) & 1 for t in range(J)]
            ones = sum(bits[burn:])/(J-burn)
            per_sample.append(ones)
            for t in range(burn, J-16, 16):
                word = (x >> t) & 65535
                for q in qs:
                    qblocks[q][word % q] += 1
            for t in range(burn, J-8, 8):
                blocks[(x >> t) & 255] += 1
            for q in qs:
                r = 1
                count = [0]*(2*q)
                for b in reversed(bits):
                    count[2*r+b] += 1
                    r = (2*r+b) % q
                rewards[q].append([z/J for z in count])
            run_rewards.append(sum(bits[i] == bits[i+1] for i in range(burn, J-1))/(J-burn-1))
        rec = dict(ones=mean_se(per_sample), equal_neighbors=mean_se(run_rewards),
                   block8_entropy=entropy(blocks), residue_word_chi2={},
                   reward_stats={})
        for q in qs:
            bins=qblocks[q]; total=sum(bins)
            # Compare to the exact distribution of a uniform 16-bit integer.
            expected=[sum(1 for w in range(r,65536,q))*total/65536 for r in range(q)]
            rec['residue_word_chi2'][q]=sum((x-y)**2/y for x,y in zip(bins,expected))
            mus=[mean_se([x[i] for x in rewards[q]]) for i in range(2*q)]
            rec['reward_stats'][q]=dict(max_abs_frequency_error=max(abs(a-1/(2*q)) for a,b in mus),
                max_standard_error=max(b for a,b in mus), all_transition_mean_se=mus)
        out['ps'][str(p)]=rec
        print('p',p,'ones',rec['ones'],'entropy8',rec['block8_entropy'],
              'mod7_chi2',rec['residue_word_chi2'][7],flush=True)
    return out


def mean_se(xs):
    m = sum(xs)/len(xs)
    return [m, math.sqrt(sum((x-m)**2 for x in xs)/max(1,len(xs)-1)/len(xs))]


def entropy(xs):
    n = sum(xs)
    return -sum(x/n*math.log2(x/n) for x in xs if x)


def fourier(S, seed):
    rng=random.Random(seed)
    ts=(8,16,32,64,128,200)
    freqs=tuple(range(1,64,2))
    out={}
    for p in (.5,.75,.9):
        sums={t:[0j]*len(freqs) for t in ts}
        bit_sums={t:0 for t in ts}
        for _ in range(S):
            v=[int(rng.random()<p) for _ in range(max(ts))]
            # x_t is inverse of first t parities; append parity zero to get
            # the true (t+1)-bit residue of Phi^{-1}(v_<t 0^infinity).
            x=y=o=0; p3=1
            for t, vt in enumerate(v,1):
                b=vt^(y&1)
                if b:
                    x |= 1 << (t-1)
                    y += p3
                if vt:
                    y=(3*y+1)//2; p3*=3; o+=1
                else:
                    y//=2
                if t in sums:
                    Z=x+((y&1) << t)
                    phase=2*math.pi*(Z/(1 << (t+1)))
                    for j,xi in enumerate(freqs):
                        sums[t][j] += cmath.exp(1j*xi*phase)
                    bit_sums[t] += (y&1)
        out[str(p)]={t:dict(fourier={xi:abs(z/S) for xi,z in zip(freqs,sums[t])},
                    max_sampled_coefficient=max(abs(z/S) for z in sums[t]),
                    next_digit_probability=(1-p)*bit_sums[t]/S+p*(1-bit_sums[t]/S)) for t in ts}
        print('fourier p',p,[(t,round(out[str(p)][t]['max_sampled_coefficient'],4)) for t in ts],flush=True)
    return dict(samples=S,seed=seed,ps=out)


def exact_fourier(depth):
    # All coefficients, with exactly normalized rational probability weights
    # represented in binary floating point for p=3/4. No sampled supremum.
    import numpy as np
    out=[]
    p=F(3,4)
    for t in range(2,depth+1):
        mass=np.zeros(1 << (t+1))
        for mask in range(1 << t):
            v=[(mask >> j)&1 for j in range(t)]
            x,o,y=inverse(v)
            Z=x+((y&1) << t)
            mass[Z]=float(p**o*(1-p)**(t-o))
        f=np.fft.fft(mass)
        odds=np.arange(1,len(f),2)
        i=int(odds[np.argmax(abs(f[odds]))])
        rec=dict(t=t,mass=float(sum(mass)),max_primitive=float(abs(f[i])),argmax=i,
                 low_frequency=float(abs(f[1])),next_digit_probability=.75-.5*float(mass[len(mass)//2:].sum()))
        if not (abs(rec['mass']-1)<1e-12):
            raise ValueError("exact interface check failed")
        out.append(rec)
        print('exhaustive Fourier',rec,flush=True)
    return out


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=('exact','samples','fourier','exact_fourier'))
    parser.add_argument('--J',type=int,default=1500)
    parser.add_argument('--S',type=int,default=1200)
    parser.add_argument('--seed',type=int,default=120312)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    if args.mode=='exact':
        data=exact_tests()
    elif args.mode=='samples':
        data=samples(args.J,args.S,args.seed)
    elif args.mode=='fourier':
        data=fourier(args.S,args.seed)
    else:
        data=exact_fourier(args.J)
    path=args.output
    path.write_text(json.dumps(data,indent=2)+'\n')
    print('written',path.name,flush=True)


if __name__=='__main__':
    main()
