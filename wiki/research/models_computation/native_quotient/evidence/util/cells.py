"""Source-conditioned affine meeting cells, with original ranks and clocks.

This is a finite construction test. A guard is never a universal supplier.
"""
from .common import ASSETS, ROOT, need

from dataclasses import dataclass
from fractions import Fraction as F
import json
from itertools import product



def T(n, a=3, b=1):
    return (a*n+b)//2 if n%2 else n//2


def rank_data(n):
    odd, twos = n, 0
    while odd%2 == 0:
        odd //= 2
        twos += 1
    cofactor, threes = odd+1, 0
    while cofactor%3 == 0:
        cofactor //= 3
        threes += 1
    return dict(odd=odd, twos=twos, ternary_divisor=3**threes,
                cofactor=cofactor, rank=cofactor*2**threes)


@dataclass(frozen=True)
class Word:
    bits: str
    odd: int
    constant: int

    @property
    def length(self):
        return len(self.bits)

    def native(self, n, a=3, b=1):
        for bit in self.bits:
            if n%2 != int(bit):
                return False
            n = T(n,a,b)
        return True

    def value(self,n):
        return F(3**self.odd*n+self.constant, 1<<self.length)


def word(n, length, a=3, b=1):
    bits, o, c = [], 0, 0
    for t in range(length):
        bit = n%2
        bits.append(str(bit))
        if bit:
            o += 1
            c = a*c+b*(1<<t)
        n = T(n,a,b)
    return Word("".join(bits),o,c)


def classify(source, donor, alpha=F(1), beta=F(0), a=3):
    """Donor original/checkpoint alpha*n+beta; both physical clocks retained."""
    t,q = source.length,donor.length
    slope = (1<<q)*a**source.odd-(1<<t)*a**donor.odd*alpha
    constant = ((1<<q)*source.constant
                -(1<<t)*(a**donor.odd*beta+donor.constant))
    if not slope:
        return dict(kind="guard" if not constant else "empty")
    return dict(kind="atom",root=-F(constant,slope))


def eligible_atom(cell, sw, dw, k, alias=1):
    if cell["kind"] != "atom":
        return False
    n = cell["root"]
    if n.denominator != 1 or n <= k:
        return False
    n = n.numerator
    m = alias*(n-k)
    if not sw.native(n) or not dw.native(m):
        return False
    need(sw.value(n) == dw.value(m), "native atom gives the literal meeting")
    return rank_data(m)["rank"] < rank_data(n)["rank"]


def finite_compiler(length=12, max_k=24):
    modulus = 1<<length
    words = [word(r,length) for r in range(modulus)]
    summary = []
    atoms = []
    for k in range(1,max_k+1):
        guards, native_atoms, priced_atoms = 0,0,0
        for r,sw in enumerate(words):
            dw = words[(r-k)%modulus]
            cell = classify(sw,dw,beta=F(-k))
            if cell["kind"] == "guard":
                guards += 1
                for h in (1,2):
                    n = r+h*modulus
                    need(sw.native(n) and dw.native(n-k), "full cell has both native words")
                    need(sw.value(n) == dw.value(n-k), "formal identity covers the cell")
                    if n%2 and (n+1)%3:
                        need(rank_data(n-k)["rank"] < n+1 == rank_data(n)["rank"],
                             "canonical-original full guard has its original price")
            elif cell["kind"] == "atom":
                n = cell["root"]
                if n.denominator != 1 or n <= k or n%modulus != r:
                    continue
                n = n.numerator
                native_atoms += 1
                need(sw.native(n) and dw.native(n-k), "atomic source condition preserves both words")
                need(sw.value(n) == dw.value(n-k), "atomic endpoint equality")
                need(n <= F(3*k,2)+(1<<(length-1)), "nonformal synchronous neighbor height bound")
                if sw.odd > dw.odd:
                    need(n <= F(1<<length,2*2**dw.odd), "more-source-odd sharper height bound")
                if eligible_atom(cell,sw,dw,k):
                    priced_atoms += 1
                    if len(atoms) < 20:
                        atoms.append(dict(n=n,k=k,t=length,source_word=sw.bits,
                                          donor_word=dw.bits,source_odd=sw.odd,donor_odd=dw.odd))
        summary.append(dict(k=k,formal_cells=guards,native_atoms=native_atoms,
                            eligible_atoms=priced_atoms))
    return dict(length=length,max_k=max_k,summary=summary,examples=atoms)


def explicit_payments():
    out = []
    for n,k,t,q,alias in [(5,4,3,3,1),(27,26,69,69,1),
                           (27,4,59,0,1),(27,4,57,0,4)]:
        m = alias*(n-k)
        sw,dw = word(n,t),word(m,q)
        cell = classify(sw,dw,alpha=F(alias),beta=F(-alias*k))
        need(cell == dict(kind="atom",root=F(n)), "exact source atom and physical clocks")
        need(eligible_atom(cell,sw,dw,k,alias), "complete positive donor price")
        nr,mr=rank_data(n),rank_data(m)
        out.append(dict(n=n,m=m,k=k,alias=alias,t=t,q=q,value=str(sw.value(n)),
                        original_R=nr["rank"],donor=mr,source_word=sw.bits,
                        donor_word=dw.bits,kind=cell["kind"]))
    return out


def rejected_price():
    n,m=485,484
    sw,dw=word(n,3),word(m,3)
    need(classify(sw,dw,beta=F(-1)) == dict(kind="guard"),"formal neighbor guard is an identity")
    need(sw.bits=="100" and dw.bits=="001" and sw.value(n)==dw.value(m),
         "the rejected-price meeting is fully native")
    nr,mr=rank_data(n),rank_data(m)
    need((nr["rank"],mr["rank"])==(64,122),"smaller numerical head can cost more")
    return dict(source=n,donor=m,source_price=nr,donor_price=mr,
                t=3,q=3,value=str(sw.value(n)),verdict="reject: Q>=R")


def word_constants():
    for length in range(1,13):
        for bits in product((0,1),repeat=length):
            o,c=0,0
            for t,bit in enumerate(bits):
                if bit:
                    o+=1
                    c=3*c+(1<<t)
            need(0 <= c <= 2**(length-o)*(3**o-2**o),
                 "sharp fixed-odd-count affine constant bound")


def controls():
    root=ROOT
    rows=json.loads((root/"wiki/research/models_computation/recursive_source_guards/evidence/assets/control_cycles.json").read_text())
    for row in rows:
        a,b,cyc=row["A"],row["B"],row["cycle"]
        for x in cyc:
            sw=word(x,len(cyc),a,b)
            cell=classify(sw,Word("",0,0),a=a)
            need(cell == dict(kind="atom",root=F(x)), "complete positive control retained as an atom")
            need(sw.native(x,a,b), "every control letter is native")
    return len(rows)
