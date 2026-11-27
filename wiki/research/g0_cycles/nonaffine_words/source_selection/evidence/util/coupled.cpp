// Discovery for even-sum trinomials with an explicit minimum 2-valuation.
// Output candidates only: the Python driver decides each with full integers.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using I = __int128_t;
using U = uint64_t;
const U MOD = 4052555153018976267ULL; // 3^39
struct Node { std::array<int,3> ch{-1,-1,-1}; std::vector<int> ids; int depth; };
std::vector<Node> tree;
std::vector<I> floors;
std::vector<U> residues, powers;
uint64_t candidates = 0, pair_count = 0, calls = 0;
uint64_t limit = 1000;
U offset=0;std::vector<int> eligible;
U fa=1,fb=1,fc=1,ifc=1,base2=1;
bool stopped = false;
I parse128(std::string s) { I r=0; for(char c:s) r=r*10+c-'0'; return r; }
int build(std::vector<int> ids, int depth) {
    int me=tree.size(); tree.push_back(Node{});
    tree[me].ids=ids; tree[me].depth=depth;
    if(ids.size()<=1 || depth==39) return me;
    std::array<std::vector<int>,3> part;
    for(int i:ids) part[(residues[i]/powers[depth])%3].push_back(i);
    for(int c=0;c<3;c++) if(!part[c].empty()) {
        int child=build(std::move(part[c]),depth+1); tree[me].ch[c]=child;
    }
    return me;
}
void output(int a,int b,int c,int sign,int p) {
    std::cout<<a<<' '<<b<<' '<<c<<' '<<sign<<' '<<p<<'\n';
    candidates++;
    if(candidates>=limit) stopped=true;
}
void scan_range(int node,I target,I radius,int a,int b,int sign,int p) {
    const auto &ids=tree[node].ids;
    auto it=std::lower_bound(ids.begin(),ids.end(),target-radius,
        [](int i,I val){return I(fc)*floors[i]<val;});
    while(it!=ids.end() && I(fc)*floors[*it]<=target+radius && !stopped) {
        output(a,b,*it,sign,p); ++it;
    }
}
void query(int a,int b,int sign) {
    U sum=(__uint128_t(fa)*residues[a]+__uint128_t(fb)*residues[b]+offset)%MOD;
    sum=(__uint128_t(sum)*ifc)%MOD;
    U desired=sign==-1?sum:(sum?MOD-sum:0);
    I target=I(fa)*floors[a]+I(fb)*floors[b]+2;
    if(sign==1)target=-target;
    int node=0;
    while(node>=0 && !stopped) {
        calls++;
        const auto &v=tree[node];
        int p=v.depth;
        if(v.ids.size()==1 || p==39) {
            for(int c:v.ids) {
                U diff=(residues[c]+MOD-desired)%MOD;
                if(diff==0) output(a,b,c,sign,39);
                else {
                    int val=0; while(diff%3==0) {diff/=3;val++;}
                    I dist=target-I(fc)*floors[c]; if(dist<0)dist=-dist;
                    if(dist<=I(base2)*powers[val]+fa+fb+fc) output(a,b,c,sign,val);
                }
                if(stopped) break;
            }
            break;
        }
        int digit=(desired/powers[p])%3;
        for(int r=0;r<3;r++) if(r!=digit && v.ch[r]>=0 && !stopped)
            scan_range(v.ch[r],target,I(base2)*powers[p]+fa+fb+fc,a,b,sign,p);
        node=v.ch[digit];
    }
}
int main(int argc,char**argv) {
    std::ifstream in(argv[1]); int n;in>>n>>offset;
    if(argc>2)limit=std::stoull(argv[2]);
    if(argc>5) {fa=std::stoull(argv[3]);fb=std::stoull(argv[4]);fc=std::stoull(argv[5]);}
    // Coefficients are powers of two, at least one odd and an odd number odd.
    if(argc>6)base2=std::stoull(argv[6]);
    if((base2==1 && !(fa+fb+fc & 1)) || (fa&(fa-1)) || (fb&(fb-1)) || (fc&(fc-1))) return 2;
    for(U v=fc;v>1;v/=2)ifc=__uint128_t(ifc)*((MOD+1)/2)%MOD;
    fa=1;fb=1;fc=2;base2=2;ifc=(MOD+1)/2;
    floors.resize(n);residues.resize(n);eligible.resize(n);
    for(int i=0;i<n;i++){std::string s;in>>s>>residues[i]>>eligible[i];floors[i]=parse128(s);}
    powers.resize(40);powers[0]=1;for(int i=1;i<=39;i++)powers[i]=3*powers[i-1];
    std::vector<int> ids(n);std::iota(ids.begin(),ids.end(),0);
    std::sort(ids.begin(),ids.end(),[](int a,int b){return floors[a]<floors[b];});
    tree.reserve(n*20);build(ids,0);
    for(int a=0;a<n&&!stopped;a++) {
        if(!eligible[a])continue;
        for(int b=a;b<n&&!stopped;b++) {
            if(!eligible[b])continue;
            query(a,b,-1);if(!stopped)query(a,b,1);pair_count++;
        }
        if(a%1000==0)std::cerr<<"progress "<<a<<" pairs "<<pair_count<<" candidates "<<candidates<<'\n';
    }
    std::cerr<<"complete "<<!stopped<<" pairs "<<pair_count<<" queries "<<calls<<" candidates "<<candidates<<" nodes "<<tree.size()<<'\n';
}
