"""Finite, exact and optimization-safe inverse-code mean certificates."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

checks = 0


def need(ok, reason):
    global checks
    checks += 1
    if not ok:
        raise RuntimeError(reason)


def clock(w):
    return F(3**w.count('1'), 2**len(w))


def path(y, w, pruned):
    if y <= 0 or (pruned and y % 3 == 0):
        return False
    for b in w:
        if b == '0':
            y *= 2
        else:
            if (2*y-1) % 3:
                return False
            y = (2*y-1)//3
        if y <= 0 or (pruned and y % 3 == 0):
            return False
    return True


def verify_small():
    # Each selected path has a fixed full guard on the displayed residue cell.
    full = {0:'0', 3:'0', 6:'0', 1:'01', 7:'01', 4:'011',
            2:'1', 5:'1', 8:'11'}
    unit_groups = [('11',[17,26]), ('011',[13,22]), ('1',[2,8,11,20]),
                   ('01',[1,4,10,19]), ('0',[5,7,14,16,23,25])]
    unit = {a:w for w, aa in unit_groups for a in aa}
    need(set(full) == set(range(9)), 'full residue partition')
    need(set(unit) == {a for a in range(27) if a % 3}, 'unit residue partition')
    for table, mod, pruned in ((full,9,False), (unit,27,True)):
        for a,w in table.items():
            need(mod % 3**(w.count('1')+int(pruned)) == 0,
                 'cell fixes the complete guard')
            for lift in (0,1,10**6):
                y = (a if a else mod) + mod*lift
                need(path(y,w,pruned), 'nonliteral or nonpositive selected path')
        need(sum(map(clock,table.values()), F(0))/len(table) == F(25,24),
             'adaptive mean is not 25/24')
    # Complete residue censuses verify the fixed-word mass identity for every
    # nonempty word of length at most seven, with and without unit pruning.
    for length in range(1,8):
        for bits in product('01',repeat=length):
            w=''.join(bits)
            p=w.count('1')
            mod=3**(p+1)
            unit_count=full_count=0
            for y in range(1,mod+1):
                full_count+=path(y,w,False)
                unit_count+=path(y,w,True)
            need(F(full_count,mod)*clock(w)==F(1,2**length), 'full fixed-word mean')
            need(F(unit_count,2*mod//3)*clock(w)==F(1,2**length), 'pruned fixed-word mean')
    W=('01','1')
    unpruned_unit=pruned_unit=F(0)
    for y in range(1,10):
        if y%3:
            unpruned_unit+=sum((clock(w) for w in W if path(y,w,False)),F(0))/6
            pruned_unit+=sum((clock(w) for w in W if path(y,w,True)),F(0))/6
    need(unpruned_unit==F(9,8) and pruned_unit==F(3,4), 'normalization distinction')


def verify_certificate():
    W = ('01','000101','000001101','000100000111','00010001011','1','001',
         '11','011','111','0111','1011','1111')
    counts=Counter()
    total=F(0)
    for w in W:
        p=w.count('1')
        need(1<=p<=4 and len(w)<=12 and 3*p>=len(w), 'word ratio or size')
        need(p<4 or w.endswith('1'), 'max-count terminal odd letter')
    for a in range(1,243):
        if not a%3:
            continue
        candidates=[w for w in W if path(a,w,True)]
        need(bool(candidates), 'uncovered unit cell')
        w=max(candidates,key=lambda v:(clock(v),-len(v),v))
        counts[w]+=1
        total+=clock(w)
        for lift in (1,10**6):
            need(path(a+243*lift,w,True), 'selected cell guard')
    expected={'000001101':6,'000100000111':1,'00010001011':2,'000101':18,
              '001':27,'01':36,'011':12,'0111':6,'1':30,'1011':6,
              '11':12,'111':4,'1111':2}
    need(counts==expected and sum(counts.values())==162, 'complete selection census')
    need(total/162==F(77117,73728)>1, 'adaptive certificate mean')


def verify_displayed_tables():
    import json
    from pathlib import Path
    tables=json.loads((Path(__file__).resolve().parents[1]/'evidence/table_codes.json').read_text())['tables']
    expected=[(12,7,F(3659,4096),F(6805,8192),F(6805,8192),True),
              (36,41,F(11965,8192),F(199861,196608),F(13247,16384),False)]
    for rows,(nr,nw,kraft,total,maximum,prefixfree) in zip(tables,expected):
        need(len(rows)==nr, 'displayed row count')
        need(sum((F(1,mod) for a,mod,ws in rows),F(0))==F(2,3),'unit partition mass')
        allwords=set()
        mean=meanmax=F(0)
        for i,(a,mod,ws) in enumerate(rows):
            need(0<a<mod and a%3!=0, 'unit residue')
            mm=mod
            while mm%3==0:
                mm//=3
            need(mm==1,'ternary power modulus')
            for aa,mod2,_ in rows[:i]:
                need((a-aa)%min(mod,mod2)!=0,'overlapping ternary cells')
            for w in ws:
                allwords.add(w)
                need(mod%3**(w.count('1')+1)==0,'full pruned conductor')
                need(3*w.count('1')>=len(w),'actual word ratio')
                for lift in (0,1,10**6):
                    need(path(a+mod*lift,w,True),'displayed pruned path')
            need(all(not x.startswith(y) for x in ws for y in ws if x!=y),
                 'within-row prefix overlap')
            mass=F(3,2*mod)
            mean+=mass*sum((clock(w) for w in ws),F(0))
            meanmax+=mass*max(map(clock,ws))
        need(len(allwords)==nw,'binary union count')
        need(sum((F(1,2**len(w)) for w in allwords),F(0))==kraft,'union Kraft sum')
        need(all(not x.startswith(y) for x in allwords for y in allwords if x!=y)==prefixfree,
             'global prefix condition')
        need(mean==total and meanmax==maximum,'displayed table means')
