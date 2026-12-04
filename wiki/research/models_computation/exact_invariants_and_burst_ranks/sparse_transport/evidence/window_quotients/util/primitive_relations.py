"""Deflate source-independent zeros without assuming actual nonvanishing."""
import json
from math import gcd
from flint import fmpz_mat

from window_arithmetic import A,B,M,d,c0,CORPUS,ROOT,codes,need,kernel


def affine(bits,t,c):
    D=len(c)-1
    U=sum(x*A**m*B**(D-m) for m,x in enumerate(c))
    V=sum(x*sum(A**(m-1-j)*B**(D-m+j)*bits[t+j] for j in range(m))
          for m,x in enumerate(c))
    return U,V


def multiply(c):
    return [-A*c[0]]+[B*c[i-1]-A*c[i] for i in range(1,len(c))]+[B*c[-1]]


def deflate(bits,values,t,w,c):
    initial=sum(map(abs,c));steps=0
    while True:
        need(all(sum(x*e for x,e in zip(c,bits[t+j:]))==0 for j in range(w)),
             'current integral window kernel')
        U,V=affine(bits,t,c)
        Z=sum(x*y for x,y in zip(c,values[t:]))
        need(B**(len(c)-1)*Z==U*values[t]+M*d*V,'literal affine evaluation')
        if (U,V)!=(0,0):
            break
        need(len(c)>1 and c[0]%A==0,'integral primitive polynomial division')
        h=[-c[0]//A]
        for i in range(1,len(c)-1):
            num=B*h[-1]-c[i]
            need(num%A==0,'integer division at every coefficient')
            h.append(num//A)
        need(B*h[-1]==c[-1] and multiply(h)==c,'exact full polynomial division')
        need(M*sum(map(abs,h))<=sum(map(abs,c)),'deflation decreases norm')
        c=h;w+=1;steps+=1
    need(M**steps*sum(map(abs,c))<=initial,'all-depth norm accounting')
    zero_line=None
    if Z==0:
        need(t>=1 and values[t]%d==0,'native integral normalization')
        v=values[t]//d
        need(gcd(v,M)==1,'retain native congruence')
        need(U%M==0 and V==-(U//M)*v and U!=0,'exact remaining source-dependent line')
        zero_line=dict(multiplier=str(U//M),Vt=str(v))
    return dict(w=w,N=len(c),steps=steps,initial_H=str(initial),H=str(sum(map(abs,c))),
                coefficients=c,U=str(U),V=str(V),Z=str(Z),zero_line=zero_line)


def short_pool(bits,values,t,w,N):
    budget=max(1,max(bits))*N*N
    rows=kernel(bits,t,w,N)
    retained=[deflate(bits,values,t,w,row) for row in rows if sum(map(abs,row))<=budget]
    image=fmpz_mat([[int(row['U']),int(row['V'])] for row in retained])
    all_image=fmpz_mat([list(affine(bits,t,row)) for row in rows])
    return dict(budget=str(budget),selected=len(retained),basis_rows=len(rows),
                short_image_rank=image.rank(),full_image_rank=all_image.rank(),
                all_short_actual_zero=all(row['Z']=='0' for row in retained))


def main():
    words=codes(640);out={'native':[],'control':[]}
    for item in json.loads((CORPUS/'windows/assets/actual_sources.json').read_text()):
        name=item['code'];bits=words[name][:item['L']]
        values=[int(item['Y0'])]
        for bit in bits:
            num=A*values[-1]+M*d*bit
            need(num%B==0,'same fixed original')
            values.append(num//B)
        rows=[]
        for w,t in ((8,1),(12,4),(16,8)):
            N=2*w
            base=min(kernel(bits,t,w,N),key=lambda row:sum(map(abs,row)))
            need(sum(map(abs,base))<=N*N,'native polynomial pigeonhole bound attained')
            original=deflate(bits,values,t,w,base)
            inflated=base[:]
            for _ in range(3):
                inflated=multiply(inflated)
            repaired=deflate(bits,values,t,w-3,inflated)
            need(repaired['coefficients']==original['coefficients'],
                 'deliberate triple zero recovered without source replacement')
            need(repaired['steps']==original['steps']+3,'all three factors removed')
            pool=short_pool(bits,values,t,w,N)
            rows.append(dict(t=t,w=w,original=original,triple_repair=repaired,short_pool=pool))
            print(name,w,t,'norm',original['H'],'Zzero',original['Z']=='0',
                  'removed',repaired['steps'],'short/full image ranks',
                  pool['short_image_rank'],pool['full_image_rank'],flush=True)
        out['native'].append(dict(code=name,source=item['source'],
                                  atom_denominator=item['atom_denominator'],tests=rows))
    y=1;bits=[];values=[M*y+c0]
    for _ in range(64):
        bit=-(A*y+c0)*pow(d,-1,B)%B
        y=(A*y+c0+d*bit)//B
        bits.append(bit);values.append(M*y+c0)
    for w,t in ((8,1),(12,4)):
        N=2*w
        base=min(kernel(bits,t,w,N),key=lambda row:sum(map(abs,row)))
        need(sum(map(abs,base))<=max(bits)*N*N,'larger-alphabet polynomial bound')
        row=deflate(bits,values,t,w,base)
        need(row['zero_line'] is not None,'primitive image need not detect actual source')
        row['short_pool']=short_pool(bits,values,t,w,N)
        need(row['short_pool']['short_image_rank']==1 and row['short_pool']['full_image_rank']==2,
             'qualitative rank two need not be affordable')
        budget=int(row['short_pool']['budget'])
        cap=values[0]+d*(B-1)
        need(budget*A**(t+N-1)*cap < B**(w+t+N-1),
             'every vector under this budget evaluates to zero in the control')
        row['all_budget_vectors_zero']=True
        out['control'].append(row)
        print('control',w,t,'norm bits',int(row['H']).bit_length(),
              'Zzero',row['Z']=='0','source-independent',row['U']=='0' and row['V']=='0',flush=True)
    (ROOT/'primitive_relations.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
