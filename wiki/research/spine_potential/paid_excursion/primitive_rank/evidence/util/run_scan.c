// Discovery only: floating rankings and stopping decisions are not exact price certificates.
// L8995 at C=1 on m=2^n-1 (a=n, b=0, d=1). After the forced run x_n=3^n-1.
// Price: lambda_u <= (3/2)^n [2(u+1)]^(41/40), u=n+s aligned (4|u), live.
// Equivalent: os*log3 - s*log2 - (41/40)log(2(n+s+1)) <= 0.
// Parities of x_(n+s) depend only on 3^n mod 2^(s+1): 512-bit arithmetic is
// exact for s<500. Early stop when the walk is STOPGAP below its start
// (scan scope only). Candidates above -thresh are printed for exact checks.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define LIMBS 8
#define MAXSTEP 500
typedef unsigned __int128 u128;
static void mul3(uint64_t *y){u128 c=0;for(int i=0;i<LIMBS;i++){u128 t=(u128)y[i]*3+c;y[i]=(uint64_t)t;c=t>>64;}}
static void shr1(uint64_t *x){for(int i=0;i<LIMBS-1;i++)x[i]=(x[i]>>1)|(x[i+1]<<63);x[LIMBS-1]>>=1;}
static void step_odd(uint64_t *x){u128 c=1;for(int i=0;i<LIMBS;i++){u128 t=(u128)x[i]*3+c;x[i]=(uint64_t)t;c=t>>64;}shr1(x);}
int main(int argc,char**argv){
  long long n0=atoll(argv[1]),n1=atoll(argv[2]);double thresh=atof(argv[3]),stopgap=atof(argv[4]);
  double l3=log(3.0),l2=log(2.0),e=41.0/40.0;
  uint64_t y[LIMBS]={1};for(long long k=0;k<n0;k++)mul3(y);
  double best=-1e9;long long bestn=-1;int bests=-1;long long capped=0,steps=0;
  long long cnt[6]={0};double tl[6]={0.0,0.5,1.0,2.0,3.0,4.0};
  for(long long n=n0;n<n1;n++,mul3(y)){
    uint64_t x[LIMBS];for(int i=0;i<LIMBS;i++)x[i]=y[i];x[0]-=1;
    int s=0,os=0;double nb=-1e9;
    for(;;){
      double lev=os*l3-s*l2;
      // liveness relative to the original: n*log(3/2)+lev>=0
      if(n*(l3-l2)+lev<0)break;
      double pr=e*log(2.0*(double)(n+s+1));
      if(((n+s)&3)==0){double r=lev-pr;if(r>nb)nb=r;
        if(r>-thresh)printf("CAND n=%lld s=%d os=%d r=%.9f\n",n,s,os,r);}
      if(lev< -stopgap)break;
      if(s>=MAXSTEP){capped++;printf("CAP n=%lld s=%d os=%d lev-pr=%.6f\n",n,s,os,lev-pr);break;}
      if(x[0]&1){step_odd(x);os++;}else shr1(x);
      s++;steps++;
    }
    if(nb>best){best=nb;bestn=n;}
    for(int j=0;j<6;j++)if(nb>-tl[j])cnt[j]++;
  }
  printf("DONE n0=%lld n1=%lld steps=%lld capped=%lld best=%.9f@%lld",n0,n1,steps,capped,best,bestn);
  for(int j=0;j<6;j++)printf(" ge-%.1f:%lld",tl[j],cnt[j]);printf("\n");return 0;}
