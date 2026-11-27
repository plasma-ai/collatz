"""Exact source interval currents and complete maximum-return graphs.

This is a finite author experiment, not an ordinary source supplier.  Run
under nice 10 and the 1 GiB wrapper.  All disposable output stays under the owner output directory.
"""
import json
import subprocess
from fractions import Fraction
from pathlib import Path

OWNER = Path(__file__).resolve().parents[1]
HERE = OWNER / "output"
ASSETS = OWNER / "assets"
CHECKS = 0

CPP = r'''
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <string>
#include <vector>
using U=std::uint64_t;
int main(int argc,char**argv){
 if(argc!=3)return 2;
 std::ifstream in(argv[1]);std::ofstream out(argv[2]);
 if(!in||!out)return 3;
 std::string name;U c,M;unsigned r;bool first=true;
 out<<"[";
 while(in>>name>>c>>M>>r){
  std::vector<unsigned> ell(r);std::vector<U> v(r);
  for(auto&x:ell)in>>x;for(auto&x:v)in>>x;
  std::vector<U> lo(r),hi(r),q(r),off(r+1);bool empty=false;
  for(unsigned j=0;j<r;++j){
   U t=1;for(unsigned k=0;k<ell[j];++k)t*=3;
   q[j]=3*t;lo[j]=(c>>ell[j])+1;hi[j]=(M+c-1)/(2*t);
   if(hi[j]<lo[j])empty=true;
   off[j+1]=off[j]+(hi[j]>=lo[j]?hi[j]-lo[j]+1:0);
  }
  U N=off[r];if(N>50000000)return 4;
  const auto cyc=std::numeric_limits<std::uint32_t>::max();
  std::vector<std::uint8_t> color(N,0);
  std::vector<std::uint32_t> rank(N,0),component(N,cyc);
  std::vector<U> path;std::vector<std::vector<U>> cycles;
  auto unpack=[&](U id){unsigned j=std::upper_bound(off.begin(),off.end(),id)-off.begin()-1;return std::pair<unsigned,U>(j,lo[j]+id-off[j]);};
  auto step=[&](U id)->U{
   auto[j,u]=unpack(id);unsigned t=(j+1)%r;
   U a=q[j]*u-c;if(!a)return N;
   U odd=a>>__builtin_ctzll(a),d=U(1)<<(ell[t]+1);
   if((odd+c)%d)return N;
   U z=(odd+c)/d;if(z<lo[t]||z>hi[t])return N;
   return off[t]+z-lo[t];
  };
  for(U root=0;root<N;++root){
   if(color[root])continue;path.clear();U z=root;
   while(z<N&&!color[z]){color[z]=1;path.push_back(z);z=step(z);}
   if(z<N&&(color[z]==1||rank[z]==cyc)){
    unsigned ci;
    if(color[z]==1){auto it=std::find(path.begin(),path.end(),z);ci=cycles.size();cycles.emplace_back(it,path.end());}
    else ci=component[z];
    for(U a:path){color[a]=2;rank[a]=cyc;component[a]=ci;}
   }else{
    U h=z<N?rank[z]:0;
    for(auto it=path.rbegin();it!=path.rend();++it){color[*it]=2;rank[*it]=++h;}
   }
  }
  auto add=[](U& a,U b){if(a>std::numeric_limits<U>::max()-b)std::exit(8);a+=b;};
  U edges=0,basin=0,maxrank=0,mass[3]={},alive[3]={},rankmoment[3]={},dual[3]={},directexit[3]={};
  std::vector<U> component_mass(cycles.size(),0);
  bool all_source_intervals=true;
  for(unsigned j=0;j<r;++j)if(v[j]<lo[j]||v[j]>hi[j])all_source_intervals=false;
  for(U id=0;id<N;++id){
   U nx=step(id);if(nx<N)++edges;
   auto[j,u]=unpack(id);
   U w[3]={1,u<=v[j]?1U:0U,u<=v[j]?v[j]+1-u:0};
   bool live=rank[id]==cyc;
   if(live){if(nx==N||rank[nx]!=cyc||component[nx]!=component[id])return 5;++basin;component_mass[component[id]]+=w[1];}
   else {if(!rank[id]||(nx==N?rank[id]!=1:rank[nx]==cyc||rank[id]!=rank[nx]+1))return 6;maxrank=std::max<U>(maxrank,rank[id]);}
   U h=live?0:rank[id],hn=nx==N||rank[nx]==cyc?0:rank[nx];
   for(unsigned a=0;a<3;++a){add(mass[a],w[a]);if(live)add(alive[a],w[a]);add(rankmoment[a],h*w[a]);add(dual[a],(h-hn)*w[a]);if(nx==N)add(directexit[a],w[a]);}
  }
  for(unsigned a=0;a<3;++a)if(dual[a]!=mass[a]-alive[a])return 7;
  if(!first)out<<",";first=false;
  out<<"{\"name\":\""<<name<<"\",\"vertices\":"<<N<<",\"edges\":"<<edges<<",\"empty_phase\":"<<(empty?"true":"false")<<",\"all_source_intervals\":"<<(all_source_intervals?"true":"false")<<",\"basin_vertices\":"<<basin<<",\"max_escape\":"<<maxrank<<",\"weights\":[";
  for(unsigned a=0;a<3;++a){if(a)out<<",";out<<"{\"mass\":"<<mass[a]<<",\"surviving_mass\":"<<alive[a]<<",\"rank_moment\":"<<rankmoment[a]<<",\"dual_pairing\":"<<dual[a]<<",\"direct_exit_mass\":"<<directexit[a]<<"}";}
  out<<"],\"cycles\":[";
  for(unsigned a=0;a<cycles.size();++a){if(a)out<<",";out<<"{\"interval_basin_mass\":"<<component_mass[a]<<",\"points\":[";bool ff=true;for(U id:cycles[a]){if(!ff)out<<",";ff=false;auto[j,u]=unpack(id);out<<"["<<j<<","<<u<<"]";}out<<"]}";}
  out<<"]}";
  std::cout<<name<<" vertices="<<N<<" cycles="<<cycles.size()<<" source_mass="<<mass[1]<<" surviving="<<alive[1]<<" dual="<<dual[1]<<"\n"<<std::flush;
 }
 out<<"]\n";
}
'''


def require(ok, msg):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise RuntimeError(msg)


def states(e, c):
    D = 2 ** sum(e) - 3 ** len(e)
    rho, B = 0, 0
    for i, a in enumerate(e):
        rho += 3 ** (len(e)-1-i) * 2 ** B
        B += a
    x = Fraction(c*rho, D)
    xs = []
    for a in e:
        require(x.denominator == 1 and x > 0 and x.numerator % 2, 'source integrality')
        xs.append(int(x))
        x = (3*x+c)/2**a
    require(x == xs[0], 'source cyclic seam')
    return xs


def main():
    HERE.mkdir(exist_ok=True)
    fixtures = json.loads((ASSETS/'boundary_carry_inputs.json').read_text())['fixed_sources']
    inputs, metadata = [], []
    for z in fixtures:
        name, e, c = z['name'], z['word'], z['forcing']
        if name not in ('E9', 'E17', 'E10'):
            continue
        K = len(e)
        choices = [None] + ([i for i, a in enumerate(e) if a == 2] if name == 'E9' else [{'E17': 5, 'E10': 7}[name]])
        xs = states(e,c)
        for extra in choices:
            free = [i for i, a in enumerate(e) if a == 1 or i == extra]
            starts = [(free[j-1]+1) % K for j in range(len(free))]
            ell = [(f-s) % K for f,s in zip(free,starts)]
            delta = [e[f]-1 for f in free]
            v = [(xs[s]-c)//2**(2*l+1) for s,l in zip(starts,ell)]
            require(all(xs[s]-c == 2**(2*l+1)*u for s,l,u in zip(starts,ell,v)), 'exact boundary coordinate')
            for j in range(len(free)):
                t=(j+1)%len(free)
                require(3**(ell[j]+1)*v[j]+c*(1-delta[j]) == 2**(2*ell[t]+1+delta[j])*v[t], 'all source rows')
            require(0 < c < 10**8 and max(xs) < 10**8 and max(ell) < 16 and len(ell) < 32, 'declared uint64 graph input range')
            require(max(v) < 10**8, 'declared uint64 weight range')
            tag = name + ('' if extra is None else '_e'+str(extra))
            inputs.append(f'{tag} {c} {max(xs)} {len(free)}\n'+' '.join(map(str,ell))+'\n'+' '.join(map(str,v)))
            # Unit forcing after flooring the normalized source: every lost
            # residue and row defect is retained, never treated as a source.
            w = [u//c for u in v]
            rem = [u%c for u in v]
            eta = []
            for j in range(len(free)):
                t=(j+1)%len(free);q=3**(ell[j]+1);p=2**(2*ell[t]+1+delta[j])
                h=q*w[j]+1-delta[j]-p*w[t]
                require(c*h == p*rem[t]-q*rem[j], 'normalization defect')
                eta.append(h)
            metadata.append(dict(name=tag, word=e, forcing=c, maximum=max(xs), ell=ell, delta=delta, v=v, normalized_v=w, remainders=rem, defects=eta))
            inputs.append(f'{tag}_unit_floor 1 {(max(xs)+c-1)//c} {len(free)}\n'+' '.join(map(str,ell))+'\n'+' '.join(map(str,w)))
    (HERE/'source_flow.cpp').write_text(CPP)
    (HERE/'source_flow_inputs.txt').write_text('\n'.join(inputs)+'\n')
    (HERE/'source_flow_metadata.json').write_text(json.dumps(metadata,indent=2)+'\n')
    subprocess.run(['c++','-std=c++17','-O3',str(HERE/'source_flow.cpp'),'-o',str(HERE/'source_flow')],check=True)
    subprocess.run([str(HERE/'source_flow'),str(HERE/'source_flow_inputs.txt'),str(HERE/'source_flow_results.json')],check=True,capture_output=True,text=True)
    out=json.loads((HERE/'source_flow_results.json').read_text())
    old={z['name']:z for z in json.loads((ASSETS/'boundary_kernel_expected.json').read_text())}
    for z in out:
        if z['name'] in old:
            want=old[z['name']]
            require((z['vertices'],z['edges'],z['basin_vertices'],len(z['cycles']),z['max_escape']) == (want['vertices'],want['edges'],want['basin_vertices'],want['cycles'],want['max_escape_steps']), 'complete native graph crosscheck')
        if z['name'].endswith('_unit_floor'):
            require(not z['cycles'], 'finite normalized unit control')
    expected=json.loads((ASSETS/'source_current_expected.json').read_text())
    require(out == expected, 'complete current and dual certificate scope')
    print(json.dumps(dict(graphs=len(out), checks=CHECKS, source_interval_survival={z['name']: z['weights'][1]['surviving_mass'] for z in out})))


if __name__ == '__main__':
    main()
