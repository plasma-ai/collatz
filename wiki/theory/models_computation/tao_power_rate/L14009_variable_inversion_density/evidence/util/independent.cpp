#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <vector>
using namespace std;
using W=uint64_t;
int main(){
 int P=1;
 for(int q=1;q<=12;q++){
  P*=3;
  int T=3*P;
  for(int k=q;k>=max(1,q-6);k--){
   vector<vector<W>> u;
   int D=T;
   constexpr W bad=1ULL<<54;
   for(int j=0;j<=k;j++,D/=3)u.emplace_back(D,bad);
   u[k][0]=0;
   for(int b=0;b<54;b++){
    W y=1ULL<<b;
    for(int l=0;l<k;l++){
     int i=y%u[l].size();
     for(auto t:u[l+1]){
      u[l][i]=min(u[l][i],3*t+y);
      i+=3;if(i>=int(u[l].size()))i-=int(u[l].size());
     }
    }
   }
   W worst=0;
   for(int i=0;i<T;i++)if(i%3)worst=max(worst,u[0][i]);
   if(worst==bad)break;
   printf("%d %d %llu\n",q,k,(unsigned long long)worst);
  }
 }
}
