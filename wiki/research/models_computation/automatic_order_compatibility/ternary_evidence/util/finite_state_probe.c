// Exact weighted finite test of total digit parity under biased Collatz cylinders.
// Enumerate r in [0,2^k). Weight 3^a/4^k is Bernoulli(3/4) on its k parities.
// Pair n=2^k+r with y=T^k(n)=3^a+T^k(r), one integer and one literal path.
#include <stdint.h>
#include <stdio.h>
typedef uint64_t U;
static U T(U n){return n&1 ? (3*n+1)/2 : n/2;}
static int parity(U n){return __builtin_parityll(n);}
int main(void){
  for(int k=4;k<=20;k+=4){
    U sum[2][2]={{0}},joint_low[2][2]={{0}},mod7[7]={0},total=0;
    U N=1ULL<<k;
    for(U r=0;r<N;r++){
      U x=r,weight=1;
      for(int j=0;j<k;j++){
        if(x&1)weight*=3;
        x=T(x);
      }
      U y=weight+x;
      int p=parity(r),q=parity(y);
      sum[p][q]+=weight;
      joint_low[p][r&1]+=weight;
      mod7[r%7]+=weight;
      total+=weight;
    }
    if(total!=(1ULL<<(2*k)))return 1;
    double source=(double)(sum[0][0]+sum[0][1])/(double)total;
    double target=(double)(sum[0][0]+sum[1][0])/(double)total;
    double c0=(double)joint_low[0][0]/(joint_low[0][0]+joint_low[1][0]);
    double c1=(double)joint_low[0][1]/(joint_low[0][1]+joint_low[1][1]);
    printf("k=%d total=%llu joint_parity=%llu,%llu,%llu,%llu even_source=%.9f even_target=%.9f even_source_given_low0=%.9f even_source_given_low1=%.9f mod7=",k,total,sum[0][0],sum[0][1],sum[1][0],sum[1][1],source,target,c0,c1);
    for(int j=0;j<7;j++)printf("%s%llu",j?",":"",mod7[j]);
    printf("\n");
  }
  return 0;
}
