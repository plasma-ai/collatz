#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <vector>
using U=uint64_t;
using W=__uint128_t;

void outvec(const std::vector<int>& v) {
  std::cout << '[';
  for (size_t i=0;i<v.size();i++) std::cout << (i ? "," : "") << v[i];
  std::cout << ']';
}

std::vector<int> word(U x,U b,int k) {
  std::vector<int> e;
  U initial=x;
  for(int i=0;i<k;i++) {
    U y=3*x+b; int a=__builtin_ctzll(y);e.push_back(a);x=y>>a;
  }
  if(x!=initial) std::abort();
  return e;
}

bool shape(const std::vector<int>& e,int r,int lo,int hi) {
  int k=e.size(),anchor=-1;
  for(int i=0;i<k;i++) if(e[i]==1 && e[(i+k-1)%k]==2){anchor=i;break;}
  if(anchor<0)return false;
  int consumed=0;
  while(consumed<k) {
    int ones=0,twos=0;
    while(consumed<k && e[(anchor+consumed)%k]==1){ones++;consumed++;}
    while(consumed<k && e[(anchor+consumed)%k]==2){twos++;consumed++;}
    if(ones!=r || twos<lo || twos>hi)return false;
  }
  return true;
}

void scan(U maxb,U bound,int maxk) {
  std::vector<W> p3(maxk+1,1);for(int k=1;k<=maxk;k++)p3[k]=3*p3[k-1];
  for(U b=1;b<=maxb;b+=2) {
    if(b%3==0)continue;
    std::vector<U> z((bound+1)/2);
    for(size_t j=0;j<z.size();j++)z[j]=2*j+1;
    bool found=false;
    for(int k=1;k<=maxk;k++) {
      U best=std::numeric_limits<U>::max(),start=0,count=0;
      for(size_t j=0;j<z.size();j++) {
        if(z[j]==0)continue;
        if(z[j]>(std::numeric_limits<U>::max()-b)/3)std::abort();
        U y=3*z[j]+b;z[j]=y>>__builtin_ctzll(y);
        if(z[j]!=2*j+1)continue;
        z[j]=0;
        if(k==1)continue;
        U x=2*j+1,m=x;
        for(int i=0;i<k;i++){m=std::max(m,x);U n=3*x+b;x=n>>__builtin_ctzll(n);}
        count++;
        if(m<best){best=m;start=2*j+1;}
      }
      if(count) {
        bool certified=true;
        for(int t=2;t<=k;t++) {
          W two=1;while(two<p3[t])two*=2;
          // m/b <= t*2^ceil(t log2 3)/(3*(2^ceil(t log2 3)-3^t)).
          if(W(b)*t*two > W(bound)*3*(two-p3[t]))certified=false;
        }
        auto e=word(start,b,k);
        bool s67=false;for(int r=3;r<=5;r++)s67|=shape(e,r,4,k);
        bool s69=shape(e,2,2,4),s71=shape(e,2,2,3);
        std::cout<<"{\"test\":\"M1\",\"b\":"<<b<<",\"K\":"<<k<<",\"minimum\":"<<start<<",\"maximum\":"<<best<<",\"certified_least\":"<<(certified?"true":"false")<<",\"L2667\":"<<(s67?"true":"false")<<",\"L2669\":"<<(s69?"true":"false")<<",\"L2671\":"<<(s71?"true":"false")<<",\"word\":";
        outvec(e);std::cout<<"}\n";found=true;break;
      }
    }
    if(!found)std::cout<<"{\"test\":\"M1\",\"b\":"<<b<<",\"no_nonfixed_through\":"<<maxk<<"}\n";
  }
}

int K,A,a[64];U D,necklaces;
struct Record {U minmax=UINT64_MAX, maxmin=0;std::vector<int> low,high;};
std::map<U,Record> records;
void visit() {
  necklaces++;
  U rho=0,power=1;
  for(int i=1;i<=K;i++){rho=3*rho+power;power<<=a[i];}
  U b=D/std::gcd(D,rho),m=rho,M=rho,cur=rho;
  for(int i=1;i<=K;i++) {
    m=std::min(m,cur);M=std::max(M,cur);
    U num=3*cur+D;
    if(num% (U(1)<<a[i]))std::abort();
    cur=num>>a[i];
  }
  if(cur!=rho)std::abort();
  auto &r=records[b];
  if(M<r.minmax){r.minmax=M;r.low=std::vector<int>(a+1,a+K+1);}
  if(m>r.maxmin){r.maxmin=m;r.high=std::vector<int>(a+1,a+K+1);}
}
void neck(int t,int p,int sum) {
  if(t>K){if(sum==A && p==K)visit();return;}
  int left=K-t,base=a[t-p];
  if(sum+base+left*a[1]<=A){a[t]=base;neck(t+1,p,sum+base);}
  for(int j=base+1;sum+j+left*a[1]<=A;j++){a[t]=j;neck(t+1,t,sum+j);}
}
void cells(int maxk) {
  U p3=3;
  for(K=2;K<=maxk;K++) {
    p3*=3;
    for(A=K+1;A<2*K;A++) {
      if((U(1)<<A)<=p3)continue;
      D=(U(1)<<A)-p3;records.clear();necklaces=0;
      for(int j=1;j*K<=A;j++){a[0]=j;a[1]=j;neck(2,1,j);}
      std::cout<<"{\"test\":\"M2\",\"K\":"<<K<<",\"A\":"<<A<<",\"D\":"<<D<<",\"primitive_necklaces\":"<<necklaces<<",\"records\":[";
      bool first=true;
      for(auto &[b,r]:records) {
        std::cout<<(first?"":",")<<"{\"d\":"<<b<<",\"minmax_numerator\":"<<r.minmax<<",\"maxmin_numerator\":"<<r.maxmin<<",\"minmax_word\":";
        outvec(r.low);std::cout<<",\"maxmin_word\":";outvec(r.high);std::cout<<'}';first=false;
      }
      std::cout<<"]}\n";
    }
  }
}
void outside(const char* filename) {
  std::ifstream input(filename);
  U b,M;int k;
  while(input>>k>>b>>M) {
    bool lower=false;U lowstart=0,lowmax=0;int lowperiod=0;
    for(U start=1;start<=b && !lower;start+=2) {
      U x=start,peak=x;
      for(int t=1;t<=k;t++) {
        U y=3*x+b;x=y>>__builtin_ctzll(y);peak=std::max(peak,x);
        if(x==start) {
          if(t>1 && (t<k || peak<M)) {lower=true;lowstart=start;lowmax=peak;lowperiod=t;}
          break;
        }
      }
    }
    std::cout<<"{\"test\":\"M2_outside\",\"d\":"<<b<<",\"K\":"<<k<<",\"maximum\":"<<M<<",\"lower\":"<<(lower?"true":"false");
    if(lower) {std::cout<<",\"target_period\":"<<lowperiod<<",\"target_maximum\":"<<lowmax<<",\"target_start\":"<<lowstart<<",\"target_word\":";outvec(word(lowstart,b,lowperiod));}
    std::cout<<"}\n";std::cout.flush();
  }
}
int main(int argc,char **argv) {
  if(argc<2)return 2;
  if(std::string(argv[1])=="scan")scan(std::stoull(argv[2]),std::stoull(argv[3]),std::stoi(argv[4]));
  else if(std::string(argv[1])=="cells")cells(std::stoi(argv[2]));
  else if(std::string(argv[1])=="outside")outside(argv[2]);
  else return 2;
}
