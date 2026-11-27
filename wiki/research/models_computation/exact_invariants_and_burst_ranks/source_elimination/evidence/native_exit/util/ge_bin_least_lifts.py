"""Complete finite GE_bin native lift trees; no infinite growth inference."""
from pathlib import Path
import json
from runtime import OUT
D=128; a=1; modulus=1
# State (least nonnegative source lift, its block endpoint, block word).
frontier=[(0,0,0)];rows=[]
def need(v,m):
    if not v:raise ArithmeticError(m)
for k in range(1,19):
    inverse=pow(a,-1,128);new=[]
    for r,h,w in frontier:
        for b,guard,c in [(0,91,287),(1,39,251)]:
            t=((guard-h)*inverse)%128
            rr=r+modulus*t;hh=(243*(h+a*t)+c)//128
            need((h+a*t)%128==guard,'native block guard')
            need((243*(h+a*t)+c)%128==0,'exact endpoint')
            need(rr>0,'positive cylinder lift')
            new.append((rr,hh,2*w+b))
    modulus*=128;a*=243;frontier=new
    least=min(frontier);need(len(frontier)==1<<k,'all block choices retained')
    if k<=10:need(len({r for r,h,w in frontier})==len(frontier),'prefix cylinders disjoint')
    r,h,w=least
    symbols=f'{w:0{k}b}';x=r;native=''
    for sym in symbols:
        word=['1101110','1110110'][int(sym)]
        for bit in word:
            need((x&1)==int(bit),'minimum literal path')
            native+=str(x&1);x=(3*x+1)//2 if x&1 else x//2
    need(x==h,'minimum endpoint reconstructed')
    if rows:need(r>=rows[-1]['minimum'],'nested survivors')
    rows.append(dict(blocks=k,count=len(frontier),minimum=r,endpoint=h,block_choices=symbols))
(OUT/'ge_bin_least_lifts.json').write_text(json.dumps({'levels':rows,'scope':'complete through 18 blocks only; unbounded least-lift growth open'},indent=2)+'\n')
print(json.dumps(rows,indent=2))
need(rows[-1]['minimum']==195821601838235018379991043324583 and rows[-1]['block_choices']=='100100010010100101','stated complete finite GE_bin result')
