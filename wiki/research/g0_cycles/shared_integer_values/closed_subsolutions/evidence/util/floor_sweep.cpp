#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
int main() {
  int k,mode;
  if (!(std::cin >> k >> mode) || k < 1 || mode < 0 || mode > 2) return 2;
  std::vector<int> e(k); std::vector<int64_t> z(k),m(k),a(k);
  for (int &v:e) std::cin>>v;
  for (int64_t &v:z) std::cin>>v;
  for(int i=0;i<k;++i) {
    if(e[i]<1 || e[i]>20 || z[i]<0 || z[i]>(INT64_MAX-1)/3) return 2;
    m[i]= mode==0 ? 1 : mode==1 ? 2 : (int64_t(2)<<e[i]);
    a[i]=0;
    if(mode==1) a[i]=1;
    if(mode==2) for(int64_t t=1;t<m[i];t+=2)
      if((3*t+1)%m[i]==(int64_t(1)<<e[i])) { a[i]=t; break; }
    z[i]-=(z[i]-a[i]+m[i])%m[i];
  }
  uint64_t sweeps=0;
  const int cutoff=mode==0?0:3;
  bool empty=*std::min_element(z.begin(),z.end())<cutoff;
  int64_t boundary=z[0];
  while(!empty) {
    if(++sweeps>2000000) return 3;
    int64_t value=boundary;
    for(int i=0;i<k;++i) {
      int j=i+1==k?0:i+1;
      z[i]=value;
      if(value<0 || value>(INT64_MAX-1)/3) return 2;
      value=(3*value+1)>>e[i];
      value-=(value-a[j])&(m[j]-1);
      if(value<cutoff) { z[j]=value;empty=true;break; }
    }
    if(empty || value==boundary) break;
    if(value>boundary) return 4;
    boundary=value;
  }
  std::cout<<sweeps<<" "<<empty<<"\n";
  for(auto v:z) std::cout<<v<<" ";
  std::cout<<"\n";
}
