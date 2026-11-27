"""One original seed, fixed first cut, and full-clock coefficient obstruction."""

from checks import require
import json
import sys
from math import gcd
from pathlib import Path


from chain import chain, grouping_data, lg, out, v3
from orbit import anchors_stretches, orbit_chain, select_chain


if __name__ == "__main__":
    w=orbit_chain(7)+[1,0]*85
    anchors=anchors_stretches(w)
    for k in [10,30,60,80]:
        ds,sts,_=select_chain(w,list(range(k+1)))
        ch=chain(ds,sts,1)
        E=sum(ch["terms"][1:])
        nu=v3(ch["A"][-1])
        require(nu<ch["Dl"][-1], "fixed_cut: nu < ch['Dl'][-1]")
        require(v3(E)==nu, 'fixed_cut: v3(E) == nu')
        C=gcd(ch["terms"][0],E)
        g=out(C)
        require(g<=out(ch["banks"][0]), "fixed_cut: g <= out(ch['banks'][0])")
        gd=grouping_data(ch["terms"],[[0],list(range(1,k+1))])
        hu=3**(ch["D"]+v3(ch["banks"][0])-nu)
        cE=E//3**nu//g
        require(cE*3**(ch["Dl"][0]+v3(ch["banks"][0]))*g >= hu*ch["A"][0], "fixed_cut: cE * 3 ** (ch['Dl'][0] + v3(ch['banks'][0])) * g >= hu * ch['A'][0]")
        print(json.dumps(dict(seed=7,original_bank=1,k=k,K=ch["K"],q=0,
                              coefficient_ratio=gd["hc"]/gd["hx"],**gd)),flush=True)
