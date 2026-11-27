// Structured native search: n=64s+50 -> 48s+38 -> 54s+44,
// s=12t+5 or 12t+9. Every endpoint is an even ternary unit;
// both endpoint valuations are (b0,b1,b10)=(1,0,2).
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using U = uint64_t;
std::vector<std::array<int,3>> trans;
int height(U x) { return 64 - __builtin_clzll(x); }
int state(U x) {
  int digits[64], len=0, q=0;
  while (x) { digits[len++]=x%3; x/=3; }
  while (len) q=trans[q][digits[--len]];
  return q;
}
std::array<long long,3> moments(U n) {
  int p[65]={};
  for (U x=n;x;x/=3) {
    int L=height(x); U y=x;
    for (int h=L;h>=1;--h) { p[h]+=1-2*int(y&1); y>>=1; }
  }
  std::array<long long,3> q={};
  for(int h=2;h<=height(n);++h) {
    long long sq=p[h]*p[h]; q[0]+=sq; q[1]+=h*sq; q[2]+=h*h*sq;
  }
  return q;
}
int main(int argc,char**argv) {
  if (argc!=3) return 2;
  std::ifstream in(argv[1]); int count=0;in>>count;
  if (!in || count!=20916) return 2;
  trans.resize(count);
  for(auto &row:trans) in>>row[0]>>row[1]>>row[2];
  if(!in || count!=20916) return 2;
  U bound=std::stoull(argv[2]), tested=0, eligible=0, hits=0;
  if (bound>200000000ULL) return 2;
  for(U t=0;t<bound;++t) for(U offset:{5ULL,9ULL}) {
    U s=12*t+offset,n=64*s+50,e=54*s+44; ++tested;
    if(height(n)!=height(e) || state(n)!=state(e)) continue;
    ++eligible;
    auto a=moments(n),b=moments(e);
    if(a[0]!=b[0] || a[1]!=b[1]) continue;
    ++hits;
    std::cout<<"{\"source\":"<<n<<",\"middle\":"<<48*s+38
       <<",\"target\":"<<e<<",\"Q2_source\":"<<a[2]
       <<",\"Q2_target\":"<<b[2]<<",\"Fplus_return\":"
       <<(a[2]==b[2]?"true":"false")<<"}"<<std::endl;
    if(a[2]==b[2]) {
      std::cout<<"{\"tested\":"<<tested<<",\"eligible\":"<<eligible
        <<",\"F0_hits\":"<<hits<<",\"found\":true}"<<std::endl;return 0;
    }
  }
  std::cout<<"{\"tested\":"<<tested<<",\"eligible\":"<<eligible
       <<",\"F0_hits\":"<<hits<<",\"found\":false}"<<std::endl;
}
