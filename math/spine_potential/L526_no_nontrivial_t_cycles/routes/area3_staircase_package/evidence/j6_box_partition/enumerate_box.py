#!/usr/bin/env python3
"""Exact j=6 box provenance check; baseline enumeration reuse is licensed by brief."""
import argparse, importlib, json, math, sys
from pathlib import Path
LIB=Path(__file__).resolve().parent.parent/'j5_box_partition'  # durable copy of the survey's area-3 staircase library
sys.path.insert(0,str(LIB))
L=importlib.import_module('area3_lib')

def fires(col,cfg,factor):
    return any(row[0] for row in col.shift_certificate(cfg,factor)[1])

class Collapse3(L.Collapse):
    def __init__(self, levels,j):
        super().__init__(levels,j,'Dp')
        lv3=levels[j-3]
        R=L.rho_int(levels[j]['w'])*lv3['D']-L.rho_int(lv3['w'])*levels[j]['D']
        a=b=0;r=R
        while r%2==0:r//=2;a+=1
        while r%3==0:r//=3;b+=1
        self.base_coef,self.base_alpha,self.base_beta=r,a,b+1
        self.mult=lv3['D'];self.R=R
        self.base_res=(self.base_coef%self.Dabs)*self.pow2[self.base_alpha]%self.Dabs*self.pow3[self.base_beta]%self.Dabs

def run(j,parts):
    levels=L.build_levels(j)
    q=levels[j]['q']; d1=L.Collapse(levels,j,'Dp');d2=L.Collapse(levels,j,'Dpp');d3=Collapse3(levels,j)
    gens={'P1':(L.gen_P1(q),8),'P2':(L.gen_P2(q),6)}
    rows=[]
    for part in parts:
        gen,factor=gens[part];total=0;after2=[]
        for cfg in gen:
            total+=1
            if not (fires(d1,cfg,factor) or fires(d2,cfg,factor)):after2.append(cfg)
        after3=[cfg for cfg in after2 if not fires(d3,cfg,factor)]
        rows.append(dict(partition=part,total=total,residual_after_Dp_Dpp=len(after2),residual_after_Dp_Dpp_Dppp=len(after3),first_after2=repr(after2[:3]),first_after3=repr(after3[:3])))
    return dict(j=j,q=q,gcd_D_D3=math.gcd(abs(levels[j]['D']),abs(levels[j-3]['D'])),R_D3=str(d3.R),D3_base_coef=str(d3.base_coef),D3_base_alpha=d3.base_alpha,D3_base_beta=d3.base_beta,rows=rows)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--j',type=int,choices=[6],required=True);ap.add_argument('--partitions',choices=['P1,P2'],required=True);ap.add_argument('--output',required=True)
    a=ap.parse_args();out=run(a.j,a.partitions.split(','));json.dump(out,open(a.output,'w'),indent=2);print(json.dumps(out))
if __name__=='__main__':main()
