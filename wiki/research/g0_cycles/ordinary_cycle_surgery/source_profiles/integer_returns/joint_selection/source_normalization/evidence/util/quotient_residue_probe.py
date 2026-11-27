from quotient_graph_probe import *


def residue_checks(word):
    c,xs,D=source(word);cuts,ts,us=normalized(word,c,xs)
    rows=[]
    for M in (6,12,24,48,96):
        inv=pow(c,-1,M)
        vals=[]
        for j,u in enumerate(us):
            r=u*inv%M or M
            vals.append((Fraction(u,c*r),j,r,u))
        value,j,res,u=min(vals)
        rows.append(dict(M=M,cut=j,source_phase=cuts[j],residue=res,value=u,
                         ratio=str(value),strict=value<1))
    ordinary_residue_coeff=[]
    for j,u in enumerate(us):
        coeff=(1 if ts[j-2]>=1 else -2)*pow(2,-(2*ts[j-1]+1),9)%9
        require((u-c*coeff)%9==0,'two-run source coefficient pays exact mod9')
        ordinary_residue_coeff.append(coeff)
    hs=[]
    for j,i in enumerate(cuts):
        if ts[j-1]==0:continue
        r=0
        while word[(i+r)%len(word)]==1:r+=1
        require((xs[i]+c)%(1<<(r+1))==0,'complete one-run H division')
        h=(xs[i]+c)//(1<<(r+1));floor=5 if r%2 else 1
        hs.append((Fraction(h,c*floor),i,r))
    return dict(word=word,c=c,rows=rows,mod9_coefficients=ordinary_residue_coeff,
                coupled_H_floor=min(hs)[0]>=1,minimum_H_ratio=str(min(hs)[0]))


def main():
    inputs=[('own',json.loads((HERE/'quotient_graph_witness.json').read_text())['word']),
            ('cross',json.loads((HERE/'quotient_cross_control_word.json').read_text())['word'])]
    out={}
    for name,w in inputs:
        r=residue_checks(w);out[name]=r
        print(name,'Hfloor',r['coupled_H_floor'],'Hratio',float(Fraction(r['minimum_H_ratio'])),flush=True)
        for x in r['rows']:print('M',x['M'],'cut',x['cut'],'residue',x['residue'],'ratio',float(Fraction(x['ratio'])),flush=True)
    (OUTPUT/'quotient_residue_results.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
