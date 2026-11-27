// Count all ordered Schur triples of phase residues modulo q<2^126.
// Multiplicities are retained. The driver checks witness numerators.
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
using U=__uint128_t;
U parse(const std::string&s){U x=0;for(char c:s)x=10*x+c-'0';return x;}
struct Hash{size_t operator()(U x)const {uint64_t a=x,b=x>>64;a^=b*0x9e3779b97f4a7c15ULL;a^=a>>30;a*=0xbf58476d1ce4e5b9ULL;a^=a>>27;a*=0x94d049bb133111ebULL;return a^(a>>31);}};
int main(int argc,char**argv){
  std::ifstream in(argv[1]);int n;std::string s;in>>n>>s;U q=parse(s);
  std::vector<U> v(n);std::unordered_map<U,std::vector<int>,Hash> ids;
  ids.reserve(n*2);
  for(int i=0;i<n;i++){in>>s;v[i]=parse(s);ids[v[i]].push_back(i);}
  uint64_t count=0, distinct=0;int emitted=0;
  for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
    U x=v[i]+v[j];if(x>=q)x-=q;
    auto it=ids.find(x);if(it==ids.end())continue;
    count+=it->second.size()*(i==j?1:2);
    for(int k:it->second){
      if(i!=j && i!=k && j!=k)distinct+=2;
      if(emitted<30 && i!=j && i!=k && j!=k){std::cout<<i<<' '<<j<<' '<<k<<'\n';emitted++;}
    }
  }
  std::cerr<<"ordered_triples "<<count<<" distinct_phase_triples "<<distinct<<" distinct_residues "<<ids.size()<<'\n';
}
