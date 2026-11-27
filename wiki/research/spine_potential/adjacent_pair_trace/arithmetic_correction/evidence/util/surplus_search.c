/* Optional finite discovery for descent_stopped_payments.md, N<=10^9.
   Exact future-surplus recurrence; logarithmic ratios are diagnostic only. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
#include <limits.h>
int main(int argc,char**argv){
 uint64_t N=argc>1?strtoull(argv[1],0,10):1000000;
 if(N<1||N>1000000000ULL){fprintf(stderr,"requires 1<=N<=10^9\n");return 2;}
 uint16_t *v=calloc(N+1,sizeof(uint16_t));
 if(!v)return 2;
 v[1]=1; /* high byte U(x,1)=0, low byte U(x,2)=1 */
 unsigned char qs[8192]; int record=0;double best=0;uint64_t arg=0;
 clock_t began=clock();
 for(uint64_t x=2;x<=N;x++){
  uint64_t y=x;int len=0;
  while(y>=x){
   if(len==8192){fprintf(stderr,"depth overflow %llu\n",(unsigned long long)x);return 3;}
   unsigned q=y&1;qs[len++]=q;
   if(q){if(y>(UINT64_MAX-1)/3)return 4;y=(3*y+1)/2;}else y/=2;
  }
  int u1=v[y]>>8,u2=v[y]&255;
  for(int j=len-1;j>=0;j--){
   int z1=qs[j]-1+u2,z2=qs[j]+u1;
   u1=z1>0?z1:0;u2=z2>0?z2:0;
  }
  if(u1>255||u2>255){fprintf(stderr,"surplus overflow\n");return 5;}
  v[x]=(u1<<8)|u2;
  if(u2>record){
   record=u2;double ratio=u2/log((double)x);
   if(ratio>best){best=ratio;arg=x;}
   printf("x=%llu U1=%d U2=%d U2/log(x)=%.12f best_ratio=%.12f\n",(unsigned long long)x,u1,u2,ratio,best);fflush(stdout);
  }
 }
 printf("DONE N=%llu max_U=%d max_ratio=%.12f at %llu cpu_seconds=%.3f\n",(unsigned long long)N,record,best,(unsigned long long)arg,(double)(clock()-began)/CLOCKS_PER_SEC);
 free(v);return 0;
}
