"""Exact residue features and excursion-aware exploratory statistics.

Inputs are literal seeds and deterministic excursion metadata. No predictor
uses the current orbit parity; w is consumed only in the next-state update.
Numerical information estimates are exploratory, not exact theorem evidence.
"""
from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

import numpy as np


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_samples(path):
    with open(path) as stream:
        return [{k: int(v) for k, v in row.items()}
                for row in csv.DictReader(stream, delimiter="\t")]


def masks(a, horizon):
    result = [[0] * 7]
    us = [1] * 7
    moduli = [a ** (i + 1) for i in range(7)]
    for t in range(1, horizon + 1):
        us = [(u + (m if u & 1 else 0)) // 2 for u, m in zip(us, moduli)]
        result.append([(result[-1][i] << 1) | ((us[i] // (a ** i)) & 1)
                       for i in range(7)])
    return result


def trace_features(n, a, burn, length, mask, literal=False):
    x, M, N, E, word = n, 1, 0, 0, 0
    us, moduli, odd_times = [], [], []
    first = [0]
    rows, values = [], [x]
    for t in range(burn + length):
        p = (N + E) & 1
        low = sum((((word ^ first[min(i, len(first)-1)]) & mask[t][i]).bit_count() & 1) << i
                  for i in range(7))
        if literal:
            literal_us = [pow(2, -(t-tau), a**(j+1))
                          for j, tau in enumerate(odd_times)]
            require(literal_us == us, "modular-halving vs inverse-power residues")
            S = sum((Fraction(u, m) for u, m in zip(us, moduli)), Fraction(0))
            require(S.numerator // S.denominator == N, "literal carry floor")
            require(M * (S-N) == x % M, "literal affine least residue")
            literal_low = sum((sum(((u // (a**i)) % a) & 1 for u in us[i:]) & 1) << i
                              for i in range(7))
            require(low == literal_low, "mask layers vs individual base digits")
        w = x & 1
        require(x // M == n // (1 << t), "exact unread seed quotient")
        require(w == (p ^ ((x // M) & 1)), "floor/predictor identity")
        if t >= burn:
            require((n >= 0 and 0 <= x < M and w == p)
                    or (n < 0 and -M <= x < 0 and w == (p ^ 1)),
                    "signed horizon")
            rows.append((w, low, N & 1, E & 1))
        N = (N + E + w) // 2
        us = [(u + (m if u & 1 else 0)) // 2 for u, m in zip(us, moduli)]
        if w:
            M *= a
            moduli.append(M)
            us.append((M+1)//2)
            odd_times.append(t)
            word |= 1 << t
            if len(first) < 7:
                first.append(word)
        E = sum(u & 1 for u in us)
        x = (a*x+1)//2 if w else x//2
        values.append(x)
    return rows, values


def features(args):
    samples = read_samples(args.input)
    max_time = max(s["burn"]+s["length"] for s in samples)
    masks_by_a = {a: masks(a, max_time) for a in (3, 5)}
    rows, offsets, metadata = [], [0], []
    used = defaultdict(set)
    for index, sample in enumerate(samples):
        a = 5 if sample["class"] == 3 else 3
        values, trace = trace_features(sample["seed"], a, sample["burn"],
                                      sample["length"], masks_by_a[a],
                                      literal=index < args.literal)
        burn, length = sample["burn"], sample["length"]
        start, end = abs(trace[burn]), abs(trace[-1])
        require(start == sample["start"] and end == sample["end"], "selected endpoints")
        require(sum(r[0] for r in values) == sample["odd_count"], "selected odd count")
        require(len(trace) == len(set(trace)), "repeated state in selected excursion")
        require(start >= 65536, "minimum sampling height")
        require(all(start < 32*abs(x) and abs(x) < 32*start
                    for x in trace[burn+1:-1]), "first-exit convention")
        require((sample["class"] == 1 and 32*end <= start)
                or (sample["class"] != 1 and end >= 32*start), "exit direction")
        key = (a, sample["seed"] < 0)
        require(used[key].isdisjoint(trace), "merged retained traces")
        used[key].update(trace)
        rows.extend(values)
        offsets.append(len(rows))
        metadata.append([sample[k] for k in ("class", "band", "cap", "length", "odd_count")])
        if (index+1) % 2500 == 0:
            print(f"features {index+1}/{len(samples)}", flush=True)
    data = np.asarray(rows, dtype=np.uint8)
    lowparity = np.asarray([int(i).bit_count() & 1 for i in data[:,1]], dtype=np.uint8)
    high = data[:,3] ^ lowparity
    np.savez_compressed(args.output, rows=data, high=high,
                        offsets=np.asarray(offsets, dtype=np.int64),
                        metadata=np.asarray(metadata, dtype=np.int64))
    print(json.dumps({"excursions":len(samples), "rows":len(rows),
                      "literal_checked_excursions":min(args.literal,len(samples)),
                      "deduplicated_observed_states":sum(map(len, used.values()))}))


SIGNS = np.asarray([[1-2*((j>>i)&1) for i in range(7)] for j in range(128)])


def mutual(table):
    total = table.sum()
    p = table/total
    product = p.sum(axis=1, keepdims=True)*p.sum(axis=0, keepdims=True)
    active = p > 0
    return float(np.sum(p[active]*np.log2(p[active]/product[active])))


def statistics(w, low, carry):
    table = np.bincount(2*low.astype(np.int64)+w, minlength=256).reshape(128,2)
    corr = ((table[:,0]-table[:,1])@SIGNS)/len(w)
    ctable = np.bincount(2*carry+w, minlength=4).reshape(2,2)
    joint = np.bincount(2*(low.astype(np.int64)+128*carry.astype(np.int64))+w,
                        minlength=512).reshape(256,2)
    return np.r_[corr, mutual(table), mutual(ctable), mutual(joint)]


def report_null(observed, null):
    center = null.mean(axis=0)
    residual = observed-center
    tail = (1+np.sum(np.abs(null-center) >= np.abs(residual), axis=0))/(len(null)+1)
    return {"mean":center.tolist(), "sd":null.std(axis=0,ddof=1).tolist(),
            "q025":np.quantile(null,.025,axis=0).tolist(),
            "q975":np.quantile(null,.975,axis=0).tolist(),
            "observed_minus_null":residual.tolist(), "two_sided_p":tail.tolist()}


def analyze(args):
    saved = np.load(args.input)
    rows, offsets, meta = saved["rows"], saved["offsets"], saved["metadata"]
    answer = {"stat_order":[f"c{i}" for i in range(7)]
              +["MI_low", "MI_carry", "MI_low_carry"],
              "permutations":args.permutations, "classes":{}}
    for cls in range(4):
        indices = np.flatnonzero(meta[:,0] == cls)
        chunks = [rows[offsets[i]:offsets[i+1]] for i in indices]
        data = np.concatenate(chunks)
        w, low, carry = data[:,:3].T
        obs = statistics(w,low,carry)
        rng = np.random.Generator(np.random.PCG64(17029+cls))
        rownull = np.asarray([statistics(rng.permutation(w),low,carry)
                              for _ in range(args.permutations)])
        # Exact length and odd count plus sampling cell; a whole parity word
        # is transferred as a block, preserving correlations inside it.
        groups = defaultdict(list)
        cursor = 0
        for i, chunk in zip(indices,chunks):
            key = tuple(int(v) for v in meta[i,1:])
            groups[key].append(np.arange(cursor,cursor+len(chunk)))
            cursor += len(chunk)
        groups = [np.asarray(v) for v in groups.values()]
        blocknull = []
        for _ in range(args.permutations):
            donor = np.arange(len(w))
            for g in groups:
                donor[g.reshape(-1)] = g[rng.permutation(len(g))].reshape(-1)
            blocknull.append(statistics(w[donor],low,carry))
        blocknull = np.asarray(blocknull)
        # Excursion-level bootstrap on pre-aggregated contingency tables.
        tables=[]
        for chunk in chunks:
            tables.append(np.bincount(2*chunk[:,1].astype(np.int64)+chunk[:,0],
                                      minlength=256).reshape(128,2))
        tables=np.asarray(tables)
        ecorr=[]
        for _ in range(args.permutations):
            table=tables[rng.integers(0,len(tables),len(tables))].sum(axis=0)
            ecorr.append(((table[:,0]-table[:,1])@SIGNS)/table.sum())
        cells={}
        for B in (40,56):
            for cap in (75,100):
                subset=[chunk for i,chunk in zip(indices,chunks)
                        if meta[i,1]==B and meta[i,2]==cap]
                d=np.concatenate(subset)
                cellobs=statistics(*d[:,:3].T)
                cellnull=np.asarray([statistics(rng.permutation(d[:,0]),d[:,1],d[:,2])
                                     for _ in range(args.permutations)])
                cells[f"{B}_{cap}"]={"excursions":len(subset),"rows":len(d),
                     "odd_fraction":float(d[:,0].mean()),"observed":cellobs.tolist(),
                     "row_null":report_null(cellobs,cellnull)}
        answer["classes"][str(cls)]={"excursions":len(indices),"rows":len(w),
            "odd_fraction":float(w.mean()),"observed":obs.tolist(),
            "row_null":report_null(obs,rownull),
            "block_null":report_null(obs,blocknull),
            "block_strata":len(groups),
            "singleton_excursions":sum(len(g) for g in groups if len(g)==1),
            "movable_row_fraction":sum(g.size for g in groups if len(g)>1)/len(w),
            "excursion_bootstrap_corr_q025":np.quantile(ecorr,.025,axis=0).tolist(),
            "excursion_bootstrap_corr_q975":np.quantile(ecorr,.975,axis=0).tolist(),
            "cells":cells}
        print(f"class {cls}: excursions={len(indices)} rows={len(w)} "
              f"correlations={obs[:7]} MI={obs[7:]}", flush=True)
        Path(args.output).write_text(json.dumps(answer,indent=2)+"\n")


def ceilings(args):
    results=[]
    for J in range(1,7):
        P=2*3**(J-1)
        if J%2:
            phases=[0]*J
            numerator=P//2
        else:
            Q=P//3
            # Rotate globally so the penultimate layer has phase zero.
            # Every individual half-period shift flips the sign, so the
            # maximum density is obtained from the absolute mean character.
            layers=[]
            for j in range(1,J):
                p=2*3**(j-1)
                layers.append([sum((pow(2,-((k-shift)%p),3**j)&1)<<k
                                   for k in range(Q)) for shift in range(p//2)])
            top=layers[-1][0]
            best=-1
            phases=None
            for lowphase in itertools.product(*(range(len(x)) for x in layers[:-1])):
                mask=top
                for j,phase in enumerate(lowphase): mask ^= layers[j][phase]
                for shift,other in enumerate(layers[-1]):
                    count=(mask^other).bit_count()
                    absolute=abs(Q-2*count)
                    if absolute>best:
                        best=absolute
                        phases=list(lowphase)+[0,shift]
                        # Top lift gives mean=(Q-2 count)/(3 Q).
                        if Q-2*count>0: phases[0]+=1  # flip layer 1
            numerator=(P+best)//2
        literal=sum(sum(pow(2,-((k-s)%(2*3**(j-1))),3**j)&1
                        for j,s in enumerate(phases,1))%2 for k in range(P))
        require(literal==numerator,"full-period maximizing witness")
        if J<=3:
            brute=max(sum(sum(pow(2,-((k-s)%(2*3**(j-1))),3**j)&1
                              for j,s in enumerate(ss,1))%2 for k in range(P))
                      for ss in itertools.product(*(range(2*3**(j-1)) for j in range(1,J+1))))
            require(brute==numerator,"unreduced maximum")
        results.append({"J":J,"period":P,"maximum_ones":numerator,
                        "density":str(Fraction(numerator,P)),"phases":phases})
    Path(args.output).write_text(json.dumps(results,indent=2)+"\n")
    print(json.dumps(results))


def calibrate(args):
    checked=0
    for a in (3,5):
        mask=masks(a,72)
        for n in range(-64,65):
            trace_features(n,a,abs(n).bit_length()+2,48,mask,literal=True)
            checked+=1
    words=0
    for a in (3,5):
        for length in range(11):
            for code in range(1<<length):
                us, moduli, M, N, E = [], [], 1, 0, 0
                r=0
                for t in range(length):
                    w=(code>>t)&1
                    r += (w ^ ((N+E)&1)) << t
                    N=(N+E+w)//2
                    us=[(u+(m if u&1 else 0))//2 for u,m in zip(us,moduli)]
                    if w:
                        M*=a;moduli.append(M);us.append((M+1)//2)
                    E=sum(u&1 for u in us)
                V=sum(u*(M//m) for u,m in zip(us,moduli))
                require(V//M==N,"arbitrary-word carry floor")
                R=V%M
                for antifix in (0,1):
                    seed=r-antifix*(1<<length)
                    x=seed
                    for t in range(length):
                        w=(code>>t)&1
                        require((x&1)==w,"binary-cylinder prefix")
                        x=(a*x+1)//2 if w else x//2
                    require(x==R-antifix*M,"full-word signed realization")
                    vs, ms, m, carry, e = us.copy(),moduli.copy(),M,N,E
                    for _ in range(24):
                        w=((carry+e)&1)^antifix
                        require(w==(x&1),"fixed/anti-fixed continuation")
                        carry=(carry+e+w)//2
                        vs=[(u+(q if u&1 else 0))//2 for u,q in zip(vs,ms)]
                        if w:
                            m*=a;ms.append(m);vs.append((m+1)//2)
                        e=sum(u&1 for u in vs)
                        x=(a*x+1)//2 if w else x//2
                words+=1
    cycles=[]
    for n,period,odds in ((-1,1,1),(-5,3,2),(-17,11,7)):
        x=n; path=[]
        for _ in range(period):
            path.append(x);x=(3*x+1)//2 if x&1 else x//2
        require(x==n and sum(y&1 for y in path)==odds,"negative cycle")
        require(3**odds>2**period,"bounded cycle with positive drift")
        cycles.append({"seed":n,"period":period,"odd_count":odds,"path":path})
    fourier=[]
    for a in (3,5):
        for J in range(1,7):
            M=a**J
            f=1-2*(np.arange(M)%2)
            magnitudes=np.abs(np.fft.fft(f)/M)
            exact_peak=1/(M*math.sin(math.pi/(2*M)))
            require(abs(float(magnitudes.max())-exact_peak)<1e-12,"Fourier peak")
            require(abs(float(magnitudes[(M-1)//2])-exact_peak)<1e-12,"resonant frequency")
            fourier.append({"a":a,"J":J,"peak":exact_peak})
    print(json.dumps({"literal_seed_checks":checked,"steps_each_after_horizon":48,
                      "prefix_words":words,"continuations_per_word":2,
                      "continuation_length":24,"negative_cycles":cycles,
                      "fourier_checks":fourier}))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="mode",required=True)
    p=sub.add_parser("features")
    p.add_argument("input");p.add_argument("output");p.add_argument("--literal",type=int,default=16)
    p=sub.add_parser("analyze")
    p.add_argument("input");p.add_argument("output");p.add_argument("--permutations",type=int,default=199)
    p=sub.add_parser("ceilings");p.add_argument("output")
    sub.add_parser("calibrate")
    args=parser.parse_args()
    {"features":features,"analyze":analyze,"ceilings":ceilings,"calibrate":calibrate}[args.mode](args)
