"""Exact counterexamples and comparison with explicit asynchronous connector interfaces."""
from checks import *


def repeats():
    rows=[]
    for s in (2,3,4,5,6):
        w=(1,2,2)*s;t=(1,1,3)*s
        d=2**sum(w)-3**len(w);g=gcd(numerator(w),d)
        require(g==d//5==gcd(numerator(t),d),'full repeated gcd')
        require(rank(w,g)==(2,2,23) and rank(t,g)==(2,1,19),'root rank charge')
        rows.append({'s':s,'K':len(w),'A':sum(w),'G':g,
                     'candidate_count':comb(sum(w)-1,len(w)-1),
                     'ratio':str(F(comb(sum(w)-1,len(w)-1),g))})
    require(rows[2]['candidate_count']<rows[2]['G'],'counting counterexample')
    return rows


def seven_pole():
    w=(1,)*6+(2,)*10;t=(1,)*6+(1,3)*5
    d=2**sum(w)-3**len(w);n=numerator(w);nt=numerator(t)
    require(7*nt==6*n-d,'seven full numerator identity')
    require(gcd(n,d)==7 and gcd(nt,d)==1,'seven gcd loss')
    return {'source':w,'target':t,'N':n,'D':d,'Nt':nt,'G':7,'Gt':1,
            'delta':d//7,'source_native_min':min(numerator(r) for r in rots(w))//7}


def false_unit_formulas():
    k=5
    u=[0]*k
    for j in range(5):
        q,r=divmod(3*j,k);u[r]+=(-1)**j*2**q
    plus=[1,0,0,1,0]
    require(mul(plus,u,2)==[9,0,0,0,0],'inverse requires 9, not 3')
    cyclo=[1,0,-1,0,1]
    require(det(matrix(cyclo,2))==13,'arbitrary cyclotomic quotient is not an S-unit')
    return {'inverse_counterexample':[5,3],'alternating_product':9,
            'cyclotomic_counterexample':[5,2],'cyclotomic_norm':13}


def additive_separator():
    w=(1,)*4+(2,)*8;t=(1,)*4+(1,3)*4
    k,a=len(w),sum(w);d=2**a-3**k;n=numerator(w);nt=numerator(t)
    u,r=solve(matrix(wordpoly(w),2**a),wordpoly(t))
    require(r==k and u is not None,'unique source quotient')
    require(any(gcd(x.denominator,d)>1 for x in u),'outside D-local multiplier module')
    require(gcd(7,d)==1 and 7*nt==6*n-d,'full-D literal admission')
    require(gcd(n,d)==gcd(nt,d)==5,'exact G despite module failure')
    require(2**a % 5 == 1 and sum(wordpoly(w)) % 5 == 0
            and sum(wordpoly(t)) % 5 == 2,
            'direct conductor-local separator at z=1 modulo five')
    require(mul([4,1]+[0]*(k-2),wordpoly(t),2**a)==[6*x for x in wordpoly(w)],
            'all-cell polynomial relation')
    # Also exhaust the entire (4,7) cell: no S-unit companion for 1222.
    norms=[]
    for ww in compositions(7,4):
        if ww!=min(rots(ww)):continue
        vv,_=alpha(ww,True)
        nn=det(matrix([int(x) for x in vv],2))
        norms.append({'word':ww,'S_free_norm':strip(nn)})
    ns=[r['S_free_norm'] for r in norms if r['word']==(1,2,2,2)]
    require(len(ns)==1 and sum(r['S_free_norm']==ns[0] for r in norms)==1,
            'complete rational companion counterexample')
    return {'source':w,'target':t,'D':d,'N':n,'Nt':nt,'G':5,
            'source_rank':rank(w,5),'target_rank':rank(t,5),
            'unique_multiplier':list(map(str,u)),'small_cell_norms':norms}


def connector_interfaces():
    cases=[('EO',(1,2),1,1),('OO',(1,),2,2),
           ('OE',(1,)*6+(2,)*6,2,1),('EE',(1,)*3+(2,)*5,1,1)]
    rows=[]
    for name,w,a,b in cases:
        if name=='EO':
            u=(a,2,2,1,2,2,2,2,b);v=(a,1,2,2,2,1,2,2,b)
            p=(a+1,1,3,1,1,1,1,b+2);q=(a,3,1,1,1,1,2,1,4,b);rr=F(1,2)
        elif name=='OO':
            u=(a,2,2,1,2,1,b);v=(a,1,1,1,2,2,2,b)
            p=(a-1,1,1,5,1,b-1);q=(a,1,2,1,2,2,1,2,b);rr=F(1,4)
        elif name=='OE':
            u=(a,b+2);v=(a,2,b);p=(a,1,b+2);q=(a+1,b);rr=F(1,2)
        else:
            u=(a,1,2,2,1,2,2,2,b);v=(a,2,1,2,2,2,1,2,b)
            p=q=(a+1,2,1,1,1,1,2,1,b+2);rr=F(1,2)
        def affine(x):return F(3**len(x),2**sum(x)),F(numerator(x),2**sum(x))
        us,ub=affine(u);vs,vb=affine(v);ps,pb=affine(p);qs,qb=affine(q)
        require(qs==rr*vs+(1-rr)*us and ps*qs==us*vs,'connector slope identities')
        require(qb==rr*vb+(1-rr)*ub and qs*pb==rr*vs*ub+(1-rr)*us*vb,'connector offset identities')
        src=w+u+w+v;t=w+p+w+q;k=len(src);aa=sum(src)
        require(k==len(t) and aa==sum(t),'connector same cell')
        d=2**aa-3**k;g=gcd(numerator(src),d);delta=d//g
        require(d>0 and aa<2*k and primitive(src),'connector source guard')
        nrot=numerator(rots(src)[len(w+u)])
        require(numerator(t)==rr*numerator(src)+(1-rr)*nrot,'connector full N identity')
        require((delta*numerator(t))%d==0,'native target admission')
        require(rank(t,gcd(numerator(t),d))[:2]<rank(src,g)[:2],'connector primitive rank')
        bs=wordpoly(src);bt=wordpoly(t)
        z,r=solve(matrix(bs,2**aa),bt)
        _,rt=solve(matrix(bt,2**aa),bt)
        row={'family':name,'K':k,'A':aa,'D':d,'source_G':g,'native_forcing':delta,
             'source_native_min':min(numerator(x) for x in rots(src))//g,
             'source_rank':rank(src,g)[:2],'target_rank':rank(t,gcd(numerator(t),d))[:2],
             'source_multiplier_rank':r,'target_multiplier_rank':rt}
        if z is None:row['pure_multiplier']='absent'
        elif r<k:row['pure_multiplier']='singular; no unit claim'
        else:
            require(mul(z,bs,2**aa)==bt,'connector pure multiplier test')
            row['pure_multiplier']='D-integral' if all(gcd(x.denominator,d)==1 for x in z) else 'not D-integral'
            row['bad_denominator_gcds']=sorted({gcd(x.denominator,d) for x in z if gcd(x.denominator,d)>1})
        rows.append(row)
    return rows


ans={'repeated_regime':repeats(),'seven_pole':seven_pole(),
     'false_unit_formulas':false_unit_formulas(),'additive_separator':additive_separator(),
     'connector_interfaces':connector_interfaces()}
(HERE/'extra_checks.json').write_text(json.dumps(ans,indent=2)+'\n')
print(json.dumps(ans,indent=2))
