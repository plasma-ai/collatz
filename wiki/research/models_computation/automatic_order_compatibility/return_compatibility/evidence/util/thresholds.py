"""Exact finite threshold circuit; no modular or sentinel arithmetic."""
import z3
import arithmetic

FALSE = z3.BoolVal(False)
TRUE = z3.BoolVal(True)

def encode(sources,mode='second',cuts=(),guarded=False,active=2,successors=None):
    cap=4; cons=[]; params=[]; values={}; names=[]
    successors=successors or {n:arithmetic.T(n) for n in sources}
    def threshold(v,k):
        if k<0:return FALSE
        return v[min(k,len(v)-1)]
    def par(name):
        v=[z3.Bool(name+'_'+str(k)) for k in range(5)]
        names.append([str(x) for x in v])
        cons.extend(z3.Implies(v[k],v[k+1]) for k in range(4))
        return v
    def sum_le(v,p,k):
        return z3.Or(*[z3.And(p[c],threshold(v,k-c)) for c in range(5)])
    def define(name,length,terms):
        v=[z3.Bool(name+'_'+str(k)) for k in range(4*length+1)]
        cons.extend(v[k]==terms(k) for k in range(len(v)))
        return v
    count=2 if mode=='both' else 1
    for c in range(count):
        seed=[[par(f's{c}_{d}_{i}') for i in range(active)] for d in range(2)]
        mats=[[[par(f'm{c}_{d}_{i}_{j}') for j in range(active+1)] for i in range(active)] for d in range(3)]
        final=[par(f'f{c}_{i}') for i in range(active)]
        cons.append(z3.Or(*[v[-1] for v in final]))
        params.append((seed,mats,final));cache={}
        def prefix(ds):
            if ds not in cache:
                if len(ds)==1:cache[ds]=seed[ds[0]-1]
                else:
                    before=prefix(ds[:-1]);out=[]
                    for i,row in enumerate(mats[ds[-1]]):
                        out.append(define(f'v{c}_{"".join(map(str,ds))}_{i}',len(ds),lambda k,row=row:z3.Or(threshold(row[0],k),*[sum_le(before[j],row[j+1],k) for j in range(active)])))
                    cache[ds]=out
            return cache[ds]
        for n in sorted(set(sources)|{successors[n] for n in sources}):
            if n==1:values[c,n]=[TRUE];continue
            ds=arithmetic.trits(n);v=prefix(ds)
            out=[z3.Bool(f'out{c}_{n}_{k}') for k in range(9*len(ds))]+[TRUE]
            cons.extend(out[k]==z3.Or(*[sum_le(v[j],final[j],k) for j in range(active)]) for k in range(9*len(ds)))
            values[c,n]=out
    def cmp(c,n,strict):
        a,b=values[c,n],values[c,successors[n]]
        return z3.And(*[z3.Implies(threshold(a,k),threshold(b,k-int(strict))) for k in range(max(len(a),len(b)))])
    paid={}
    for n in sources:
        if mode=='second':cons.append(z3.Implies(z3.Bool('need_'+str(n)),cmp(0,n,True)) if guarded else cmp(0,n,True))
        else:
            cons.append(cmp(0,n,False));p=z3.Bool('pay_'+str(n));paid[n]=p
            cons.append(z3.Implies(p,cmp(0,n,True)))
            if mode=='both':cons.append(z3.Implies(z3.Not(p),cmp(1,n,True)))
    for cut in cuts:cons.append(z3.Or(*[paid[n] for n in cut]))
    goal=z3.Goal();goal.add(*cons)
    cnf=z3.Then('simplify','tseitin-cnf')(goal)[0].dimacs()
    return cnf,params,names
