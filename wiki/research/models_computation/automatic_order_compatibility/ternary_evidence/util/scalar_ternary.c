// Finite first test of canonical base-q affine ranks. Single thread, exact integers.
// F(j)=seed[j] for 1<=j<q; F(q*m+d)=a[d]*F(m)+b[d].
// Usage: radix_rank q coefficient_bound N strict_kind offset toy
// Native map: even n/2, odd (q*n+offset)/2; source domain n>1, q does not divide n.
// toy=1 instead tests ceil(n/2), on every positive source.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef long long I;
static I f[20000];
int main(int argc,char **argv){
  if(argc!=7)return 2;
  int q=atoi(argv[1]),b=atoi(argv[2]),N=atoi(argv[3]),kind=atoi(argv[4]);
  int offset=atoi(argv[5]),toy=atoi(argv[6]);
  if(q<3||q>5||N<2||q*N+10>=20000)return 2;
  int vars=3*q-1,a[5],c[5],seed[5];
  I total=1,survive=0,max_death=0,passed=0;
  for(int j=0;j<vars;j++)total*=b+1;
  for(I code=0;code<total;code++){
    I v=code;
    for(int j=0;j<q;j++){a[j]=v%(b+1);v/=b+1;c[j]=v%(b+1);v/=b+1;}
    for(int j=1;j<q;j++){seed[j]=v%(b+1);v/=b+1;f[j]=seed[j];}
    int filled=q-1,ok=1;
    for(int n=2;n<=N;n++){
      if(!toy&&n%q==0)continue;
      int t=toy?(n+1)/2:((n&1)?(q*n+offset)/2:n/2);
      int need=n>t?n:t;
      while(filled<need){filled++;f[filled]=a[filled%q]*f[filled/q]+c[filled%q];}
      if(f[n]-f[t]<((n&1)==kind)){
        if(n>max_death)max_death=n;
        ok=0;break;
      }
    }
    if(ok){survive++;if(survive==1)passed=code;}
  }
  printf("q=%d bound=%d N=%d strict=%d offset=%d toy=%d total=%lld survivors=%lld latest_first_failure=%lld first_survivor_code=%lld\n",q,b,N,kind,offset,toy,total,survive,max_death,passed);
  return 0;
}
