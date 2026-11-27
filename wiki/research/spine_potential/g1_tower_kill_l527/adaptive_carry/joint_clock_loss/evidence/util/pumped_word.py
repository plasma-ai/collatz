"""Positional H1 repair test, plus exact finite positive-integer realizers.

The infinite word specified in the accompanying proof has no claimed integer
realizer. Each finite check constructs and pays its own least original bank.
"""

from checks import require
import json
import sys
from pathlib import Path


from chain import chain, grouping_data, lg, realizer, v3, word_from_blocks
from grouping_charge import check as check_bound


def macro(s):
    G = 2*3**(s-1)
    H = 2*G//3+s
    R = (4*G+s-1)//s
    ds = [s]*(R+1)+[H,s]
    sts = [[0]]*R+[[0]*G,[0]]
    return G,H,R,ds,sts


def check(s):
    G,H,R,ds,sts = macro(s)
    w = word_from_blocks(ds, sts+[[0]])
    x0 = realizer(w)
    M = (x0+1) >> s
    ch = chain(ds,sts,M)
    require(ch["X"] == (1 << ch["K"])*ch["banks"][-1], "pumped_word: ch['X'] == (1 << ch['K']) * ch['banks'][-1]")
    require(ch["D"] == (R+1)*s+H, "pumped_word: ch['D'] == (R + 1) * s + H")
    require(ch["K"] == ch["D"]+R+G+1, "pumped_word: ch['K'] == ch['D'] + R + G + 1")
    require(3**ch["D"] > 1 << ch["K"], "pumped_word: 3 ** ch['D'] > 1 << ch['K']")
    require(v3(ch["A"][R]) == ch["Dl"][R] == s, "pumped_word: v3(ch['A'][R]) == ch['Dl'][R] == s")
    require(all(v3(A) < D for i,(A,D) in enumerate(zip(ch["A"],ch["Dl"])) if i != R), "pumped_word: all((v3(A) < D for i, (A, D) in enumerate(zip(ch['A'], ch['Dl'])) if i != R))")
    position = 0
    scores = []
    clearances = []
    for i,d in enumerate(ds):
        scores.append(3*d-2*position)
        if i < len(sts):
            clearances.append(3*ds[i+1]-2*len(sts[i]))
            position += d+len(sts[i])
    require(all(a>b for a,b in zip(scores,scores[1:])), 'pumped_word: all((a > b for a, b in zip(scores, scores[1:])))')
    require(min(clearances) == 3*s-2, 'pumped_word: min(clearances) == 3 * s - 2')
    # Independent parity verification, not only the eliminated identity.
    x=x0
    for bit in w:
        require(bit == (x & 1), 'pumped_word: bit == x & 1')
        x=(3*x+1)//2 if bit else x//2
    good=[i for i,(A,D) in enumerate(zip(ch["A"],ch["Dl"])) if v3(A)<D]
    grouped=[]
    for r in [2,3]:
        terminals=[]
        for j in range(1,r):
            target=j*ch["K"]
            options=[i for i in good if i < len(sts)-1 and i not in terminals
                     and (not terminals or i>terminals[-1])]
            terminal=min(options,key=lambda i:abs(r*(ch["beta"][i]+ch["Kl"][i])-target))
            terminals.append(terminal)
        terminals.append(len(sts)-1)
        groups=[]
        prev=-1
        for j,last in enumerate(terminals):
            group=list(range(prev+2,last+2))
            if j==0:
                group=[0]+group
            groups.append(group)
            prev=last
        require(all(v3(ch["A"][i])==0 for i in terminals), "pumped_word: all((v3(ch['A'][i]) == 0 for i in terminals))")
        check_bound(ch,groups)
        gd=grouping_data(ch["terms"],groups)
        grouped.append(dict(r=r,terminals=terminals,margin=ch["K"]-gd["Bprim"],
                            coefficient_ratio=gd["hc"]/gd["hx"],**gd))
    return dict(s=s,G=G,H=H,ordinary_resets=R,bad_resets=1,K=ch["K"],D=ch["D"],
                log_multiplier=lg(3**ch["D"])-ch["K"],
                source_bits=M.bit_length(),min_clearance=min(clearances),
                charged_loss=ch["K"]-lg(M)-sum(lg(A) for A in ch["A"])-.01*lg(ch["X"]),
                grouping=grouped)


if __name__ == "__main__":
    for s in [3,4,5,6]:
        print(json.dumps(check(s)),flush=True)
