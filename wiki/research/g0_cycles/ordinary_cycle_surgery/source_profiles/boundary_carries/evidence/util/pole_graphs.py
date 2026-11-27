"""Replay the pole classification and exact boundary-graph first tests.

Run with the prepared uv environment, nice 10 and the 1 GiB memory wrapper.
All checks remain active under -O. C++ graph enumeration audits every escape
rank and cyclic-basin edge; smaller graphs also receive Python Kahn pruning.
Compilation and disposable output are written only under evidence/output/.
"""
import importlib.util
import itertools
import json
import subprocess
from collections import deque
from fractions import Fraction as Q
from pathlib import Path

CPP_SOURCE = r'''#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <string>
#include <vector>
using U=std::uint64_t;
struct Row {unsigned j; U u; unsigned k;};
int main(int argc,char**argv){
 if(argc!=3)return 2;
 std::ifstream in(argv[1]);std::ofstream out(argv[2]);
 if(!in||!out){std::cerr<<"unreadable input or output\n";return 2;}
 std::string name;U c,M;unsigned r;
 out<<"[";bool first=true;
 while(in>>name>>c>>M>>r){
  std::vector<unsigned> ell(r);for(auto&l:ell)in>>l;
  std::vector<U> lo(r),hi(r),q(r),offset(r+1);bool empty=false;
  for(unsigned j=0;j<r;++j){
   U p3=1;for(unsigned t=0;t<ell[j];++t)p3*=3;
   q[j]=3*p3;lo[j]=(c>>ell[j])+1;hi[j]=(M+c-2)/(2*p3);
   if(hi[j]<lo[j]){empty=true;offset[j+1]=offset[j];}
   else offset[j+1]=offset[j]+hi[j]-lo[j]+1;
  }
  U n=offset[r];if(n>60000000){std::cerr<<"refuse unbounded test "<<name<<" "<<n<<"\n";return 3;}
  const auto cyclic=std::numeric_limits<std::uint32_t>::max();
  std::vector<std::uint8_t> color(empty?0:n,0);
  std::vector<std::uint32_t> distance(empty?0:n,0);
  std::vector<U> path,best;
  U cycles=0,cycle_vertices=0,max_period=0,best_max=M,edges=0,max_escape=0,basin=0;
  auto unpack=[&](U id){unsigned j=std::upper_bound(offset.begin(),offset.end(),id)-offset.begin()-1;return std::pair<unsigned,U>(j,lo[j]+id-offset[j]);};
  auto step=[&](U id)->U{
   auto [j,u]=unpack(id);unsigned t=(j+1)%r;
   U a=q[j]*u-c;if(!a)return n;
   unsigned k=__builtin_ctzll(a);U odd=a>>k;U den=U(1)<<(ell[t]+1);
   if((odd+c)%den)return n;U v=(odd+c)/den;
   if(v<lo[t]||v>hi[t])return n;
   return offset[t]+v-lo[t];
  };
  if(!empty)for(U root=0;root<n;++root){
   if(color[root])continue;path.clear();U z=root;
   while(z<n&&!color[z]){color[z]=1;path.push_back(z);U nxt=step(z);if(nxt<n)++edges;z=nxt;}
   bool enters_cycle=z<n&&(color[z]==1||distance[z]==cyclic);
   if(z<n&&color[z]==1){
    auto start=std::find(path.begin(),path.end(),z);++cycles;U period=path.end()-start;
    if(period%r){std::cerr<<"phase cycle mismatch\n";return 4;}
    cycle_vertices+=period;
    max_period=std::max(max_period,period);U peak=0;
    for(auto it=start;it!=path.end();++it){auto[j,u]=unpack(*it);peak=std::max(peak,2*(q[j]/3)*u-c);}
    if(peak<best_max){best_max=peak;best.assign(start,path.end());}
   }
   if(enters_cycle){for(U id:path){color[id]=2;distance[id]=cyclic;++basin;}}
   else{
    U height=z<n?distance[z]:0;
    for(auto it=path.rbegin();it!=path.rend();++it){distance[*it]=++height;color[*it]=2;max_escape=std::max(max_escape,height);}
   }
  }
  // Audit every finite escape rank and every retained cyclic basin edge.
  if(!empty)for(U id=0;id<n;++id){
   U nxt=step(id);
   bool valid=distance[id]==cyclic ? nxt<n&&distance[nxt]==cyclic
     : distance[id]>0&&(nxt==n ? distance[id]==1
       : distance[nxt]!=cyclic&&distance[id]==distance[nxt]+1);
   if(!valid){std::cerr<<"invalid exact graph certificate\n";return 5;}
  }
  if(!first)out<<",";first=false;
  out<<"{\"name\":\""<<name<<"\",\"forcing\":"<<c<<",\"source_maximum\":"<<M<<",\"vertices\":"<<n<<",\"empty_phase\":"<<(empty?"true":"false")<<",\"edges\":";
  if(empty)out<<"null";else out<<edges;
  out<<",\"cycles\":"<<cycles<<",\"cycle_vertices\":"<<cycle_vertices<<",\"basin_vertices\":"<<basin<<",\"max_escape_steps\":"<<max_escape<<",\"max_block_period\":"<<max_period<<",\"best_maximum\":"<<best_max<<",\"best\":[";
  bool bf=true;for(U id:best){auto[j,u]=unpack(id);unsigned k=__builtin_ctzll(q[j]*u-c);if(!bf)out<<",";bf=false;out<<"["<<j<<","<<u<<","<<k<<"]";}out<<"]}";
  std::cout<<name<<" vertices "<<n<<" empty_phase "<<empty<<" cycles "<<cycles<<" max_period "<<max_period<<" escape_bound "<<max_escape<<" best "<<best_max<<"\n"<<std::flush;
 }
 out<<"]\n";
}
'''


HERE = Path(__file__).resolve().parents[1]
SCRATCH = HERE / 'output'
spec = importlib.util.spec_from_file_location('boundary', HERE/'util'/'boundary.py')
bc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bc)
CHECKS = 0


def need(condition, message):
    global CHECKS
    CHECKS += 1
    if not condition:
        raise RuntimeError(message)


def pole(word, r):
    K, A = len(word), sum(word)
    E, lam = 2**(A-K)-1, 2**r
    B, total = 0, 0
    for j, e in enumerate(word):
        total += 2**(B-j)
        B += e
    first = (lam//2-1)*total-E
    P, value = [], first
    for e in word:
        P.append(value)
        numerator = 2*value+E*(lam-2**e)
        need(numerator % 2**e == 0, 'integer normalized shadow')
        value = numerator//2**e
    need(value == first and min(P) > 0, 'positive shadow and full seam')
    return P


def literal(P):
    return len({n//(n & -n) for n in P}) == 1


def repeated_one_block(e, r):
    ones = [i for i, a in enumerate(e) if a == 1]
    if not ones or any(a not in (1, r) for a in e):
        return False
    gaps = [(ones[(j+1) % len(ones)]-i-1) % len(e) for j, i in enumerate(ones)]
    return min(gaps) > 0 and len(set(gaps)) == 1


def graph_data(e, c, extra):
    xs = bc.states(e, c)
    M = max(xs)
    free, starts, ell, delta, _ = bc.block_data(e, extra)
    lo = [(c >> l)+1 for l in ell]
    hi = [(M+c-2)//(2*3**l) for l in ell]
    offset = [0]
    for a, b in zip(lo, hi):
        offset.append(offset[-1]+max(0, b-a+1))
    return xs, M, free, starts, ell, delta, lo, hi, offset


def edge(j, u, c, ell, lo, hi):
    if not lo[j] <= u <= hi[j]:
        return None
    n = 3**(ell[j]+1)*u-c
    need(n > 0, 'positive graph numerator')
    k = (n & -n).bit_length()-1
    t = (j+1) % len(ell)
    value, den = (n >> k)+c, 2**(ell[t]+1)
    if value % den:
        return None
    v = value//den
    return (t, v) if lo[t] <= v <= hi[t] else None


def main():
    SCRATCH.mkdir(parents=True, exist_ok=True)
    fixtures = json.loads((HERE/'assets'/'boundary_carry_inputs.json').read_text())['fixed_sources']
    need(len(fixtures) == 4 and {row['name'] for row in fixtures} ==
         {'E9', 'E29', 'E17', 'E10'}, 'complete fixed source scope')
    fixtures += [dict(name='G241', word=[1,1,2,2,2,2,2,2,2,2,2,2,1,2,2],
                      forcing=497381, G=241)]
    by_name = {row['name']: row for row in fixtures}

    products = {}
    for a in range(1, 31):
        for b in range(a, 31):
            value = (2**a-1)*(2**b-1)
            need(value not in products, 'Mersenne-product uniqueness first test')
            products[value] = (a, b)
    words = literal_cases = 0
    for K in range(2, 8):
        for e in itertools.product(range(1, 5), repeat=K):
            if 1 not in e or max(e) == 1:
                continue
            for r in range(max(e), max(e)+3):
                P = pole(e, r)
                hit = literal(P)
                need(hit == repeated_one_block(e, r), 'complete scalar-literal pole classification')
                words += 1
                literal_cases += hit

    # Source-paid integral cofactor and native controls, including an odd scalar.
    controls = [(tuple(row['word']), row['forcing']) for row in fixtures]
    controls += [((1,1,1,4), 47), ((1,2), -1), ((1,1,1,2,1,1,4), -1)]
    nonbinary = None
    for e, c in controls:
        r, K, A = max(e), len(e), sum(e)
        P, xs = pole(e, r), bc.states(e, c)
        E, W, B = 2**(A-K)-1, [], 0
        for a in e:
            W.append(2**B)
            B += a
        H = [Q((p+E)*w, 2**r-2) for p, w in zip(P, W)]
        V = [p*w for p, w in zip(P, W)]
        J = [(2**r-3)*E*w*x-c*(2**r-2)*h for w, x, h in zip(W, xs, H)]
        need(all(z.denominator == 1 and z > 0 for z in J), 'source-paid integral positive cofactor')
        for i in range(K):
            nxt = J[(i+1) % K]*(2**A if i == K-1 else 1)
            need(nxt == 3*J[i]+c*V[i], 'full cofactor seam')
        if e == (1,1,1,4):
            nonbinary = dict(P=P, V=V, J=list(map(int, J)))
            need(V == [21,140,476,1344] and not literal(P), 'nonbinary positivity repair misses literalness')
    for e, c, mult in [((1,2),-1,3), ((1,1,1,2,1,1,4),-1,3),
                       ((1,1,5),1,5), ((1,3,3),1,5)]:
        bc.states(e, c, mult)
    P = pole((1,3,3), 3)
    need(P == [3,48,12] and literal(P), 'common odd factor three survives on native five control')
    need(bc.states((5,1,1),1,5) == [83,13,33], 'native five shadow does not exclude actual cycle')
    need([2*h-7*w for h,w in zip((2,11,36,100),(1,2,4,8))] == [-3,8,44,144],
         'pole-four nonbinary positivity failure')
    for q in range(2, 33):
        D = 2*4**q-3**(q+1)
        need(D >= 5 and bc.gcd(D,6) == 1 and (2*3**q) % D != 0,
             'one-one binary source is nonintegral')

    # Complete fixed-count maximum faces, including repeated face memberships.
    face_expected = json.loads((HERE/'assets'/'maximum_face_expected.json').read_text())
    need(len(face_expected) == 4 and {row['name'] for row in face_expected} ==
         {'E9', 'E17', 'E10', 'G241'}, 'complete maximum face scope')
    for old in face_expected:
        row = by_name[old['name']]
        e, c, G = row['word'], row['forcing'], row['G']
        tested = admitted = 0
        best = None
        for extra in [None]+[i for i, a in enumerate(e) if a == 2]:
            free, _, _, _, _ = bc.block_data(e, extra)
            for k in bc.weak(sum(e)-len(e), len(free)):
                f = bc.word(free, k, len(e))
                tested += 1
                if bc.rho(f) % G:
                    continue
                ys = bc.states(f, c)
                admitted += 1
                best = max(ys) if best is None else min(best, max(ys))
        need((tested, admitted, best) == (old['tested'],old['admitted'],old['best']['maximum']),
             'complete maximum face result')

    # Regenerate all declared graph inputs from the actual source equations.
    expected = json.loads((HERE/'assets'/'boundary_kernel_expected.json').read_text())
    declared_names = {'E9', 'E17', 'E10', 'G241', 'E17_e5', 'E10_e7'}
    declared_names.update(f'E9_e{i}' for i in (1, 3, 4, 6, 7, 8))
    declared_names.update(f'G241_e{i}' for i in (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14))
    need(len(expected) == 24 and {row['name'] for row in expected} == declared_names,
         'complete declared maximum graph scope')
    graph_input = SCRATCH/'graphs.txt'
    metadata = {}
    with graph_input.open('w') as output:
        for old in expected:
            name = old['name']
            root, sep, tail = name.partition('_e')
            extra = int(tail) if sep else None
            row = by_name[root]
            data = graph_data(row['word'], row['forcing'], extra)
            _, M, _, _, ell, _, lo, hi, offset = data
            need(M == old['source_maximum'] and offset[-1] == old['vertices'], 'exact graph range')
            c, limit = row['forcing'], 2**64
            need(0 < c < M < limit and M+c < limit and 0 < len(ell) < 2**32
                 and offset[-1] <= 60000000
                 and all(0 <= l < 63 and 3**(l+1) < limit
                         and 3**(l+1)*low > c
                         and 3**(l+1)*max(high, 0)+c < limit
                         for l, low, high in zip(ell, lo, hi)),
                 'all C++ arithmetic, shifts and graph indices are in range')
            metadata[name] = (row, extra, data)
            output.write(' '.join(map(str,[name,row['forcing'],M,len(ell),*ell]))+'\n')
    binary, result_path = SCRATCH/'kernel', SCRATCH/'kernel.json'
    cpp_source = SCRATCH/'boundary_kernel.cpp'
    cpp_source.write_text(CPP_SOURCE)
    subprocess.run(['c++','-O2','-std=c++17',str(cpp_source),'-o',str(binary)], check=True)
    subprocess.run([str(binary),str(graph_input),str(result_path)], check=True, capture_output=True, text=True)
    actual = json.loads(result_path.read_text())
    need(actual == expected, 'complete rebuilt graph results and audited escape certificates')

    # Independently prune all smaller nonempty graphs in Python.
    python_graphs = 0
    for record in actual:
        row, extra, data = metadata[record['name']]
        xs, M, free, starts, ell, delta, lo, hi, offset = data
        c, N = row['forcing'], offset[-1]
        if not record['empty_phase'] and N < 100000:
            next_ids, indegree = [N]*N, [0]*N
            for j in range(len(ell)):
                for u in range(lo[j], hi[j]+1):
                    i = offset[j]+u-lo[j]
                    target = edge(j, u, c, ell, lo, hi)
                    if target is not None:
                        t, v = target
                        nxt = offset[t]+v-lo[t]
                        next_ids[i] = nxt
                        indegree[nxt] += 1
            queue = deque(i for i, degree in enumerate(indegree) if degree == 0)
            removed = 0
            while queue:
                i = queue.popleft()
                removed += 1
                nxt = next_ids[i]
                if nxt < N:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            need(N-removed == record['cycle_vertices'], 'independent Kahn cycle-vertex count')
            python_graphs += 1
        if record['best']:
            es, ys = [], []
            for j, u, k in record['best']:
                for i in range(ell[j]+1):
                    ys.append(3**i*2**(ell[j]+1-i)*u-c)
                    es.append(1 if i < ell[j] else k+1)
            need(bc.states(es, c) == ys and c < min(ys) <= max(ys) < M,
                 'independent actual whole-cycle reconstruction')
            need(max(ys) == record['best_maximum'], 'exact best graph witness maximum')

    # Complete stated source-coordinate seed attempts, with no unresolved walk.
    seed_attempts = seed_hits = longest = 0
    for row in fixtures:
        e, c = row['word'], row['forcing']
        for extra in [None]+[i for i, a in enumerate(e) if a == 2]:
            xs, M, free, starts, ell, delta, lo, hi, _ = graph_data(e, c, extra)
            v = [int(Q(xs[i]-c,2**(2*l+1))) for i,l in zip(starts,ell)]
            for j in range(len(free)):
                t = (j+1) % len(free)
                modulus = 2**(2*ell[t]+1+delta[j])
                mirror = (-v[j]) % modulus or modulus
                for start in (v[j],v[j]//2,(v[j]+1)//2,mirror):
                    seed_attempts += 1
                    state, seen = (j,start), set()
                    while state is not None and state not in seen:
                        need(len(seen) < 100000, 'seed walk completed within declared first-test limit')
                        seen.add(state)
                        state = edge(*state,c,ell,lo,hi)
                    longest = max(longest,len(seen))
                    seed_hits += state is not None
    need((seed_attempts,seed_hits,longest) == (1728,0,8), 'all source-coordinate first tests')
    print(json.dumps(dict(checks=CHECKS,pole_tests=words,literal_pole_cases=literal_cases,
                          graphs=len(actual),python_graphs=python_graphs,
                          seed_attempts=seed_attempts,seed_hits=seed_hits,
                          nonbinary=nonbinary,status='all exact pole and graph checks passed')))


if __name__ == '__main__':
    main()
