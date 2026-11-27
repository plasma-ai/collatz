// Complete candidate sieve for |C_i-C_j| < 2^v2 3^v3 D.
// Floors and residues are exact. A zero residue emits an unconditional
// candidate; Python decides every candidate using the full numerators.
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
using U=__uint128_t;
U read128(const std::string&s){U x=0;for(char c:s)x=10*x+c-'0';return x;}
int main(int argc,char**argv){
  std::ifstream in(argv[1]); int n;in>>n;
  std::vector<U> f(n);std::vector<uint64_t> r2(n),r3(n);
  for(int i=0;i<n;i++){std::string s;in>>s>>r2[i]>>r3[i];f[i]=read128(s);}
  uint64_t count=0;
  for(int i=0;i<n;i++)for(int j=0;j<i;j++){
    uint64_t x=r2[i]-r2[j], y=r3[i]>r3[j]?r3[i]-r3[j]:r3[j]-r3[i];
    if(!x||!y){std::cout<<i<<' '<<j<<'\n';count++;continue;}
    int a=__builtin_ctzll(x); U b=1;
    while(y%3==0){b*=3;y/=3;}
    U t=b<<a, d=f[i]>f[j]?f[i]-f[j]:f[j]-f[i];
    if(d<=t){std::cout<<i<<' '<<j<<'\n';count++;}
  }
  std::cerr<<"candidates "<<count<<'\n';
}
