// Discovery only: floating rankings and stopping decisions are not exact price certificates.
// Clock-free polynomial price P_A: max_(u<sigma) lambda_u <= C(m+1)^A.
// For every m in [1,M) follow T to the dip predicted by a floating omin
// table and record L=max log(lambda_u) before that dip. Print the m with
// the largest L/log(m+1) and the largest L-2log(m+1) for exact rechecks.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned __int128 u128;
int main(int argc,char**argv){
  long long M=atoll(argv[1]);int cap=4000;int *omin=malloc(sizeof(int)*(cap+2));
  double l3=log(3.0),l2=log(2.0);
  for(int u=0;u<=cap;u++){omin[u]=(int)ceil(u*l2/l3-1e-12);}
  // Irrationality alone does not certify this floating threshold table.
  double bestA[8]={0};long long bestAm[8]={0};double best2=-1e9;long long best2m=0;long long overflow=0,capped=0;
  for(long long m=1;m<M;m++){
    u128 x=m;int o=0,u=0;int bo=0,bu=0;double L=0;
    for(;;){
      if(u>0&&o<omin[u])break;
      double l=o*l3-u*l2;if(l>L){L=l;bo=o;bu=u;}
      if(u>=cap){capped++;break;}
      if(x&1){if(x>((u128)1<<120)){overflow++;break;}x=(3*x+1)>>1;o++;}else x>>=1;
      u++;
    }
    double lm=log((double)m+1.0);
    double A=L/lm, d2=L-2*lm;
    for(int j=0;j<8;j++){if(A>bestA[j]){for(int k=7;k>j;k--){bestA[k]=bestA[k-1];bestAm[k]=bestAm[k-1];}bestA[j]=A;bestAm[j]=m;break;}}
    if(d2>best2){best2=d2;best2m=m;}
  }
  printf("M=%lld capped=%lld overflow=%lld\n",M,capped,overflow);
  for(int j=0;j<8;j++)printf("A-top m=%lld A=%.6f\n",bestAm[j],bestA[j]);
  printf("max L-2log(m+1)=%.6f at m=%lld\n",best2,best2m);return 0;}
