/* Optional finite discovery for descent_stopped_payments.md, N<=10^9.
   Exact beta=0 boundary maximum; stop traces when Qhat becomes constant.
   All range maxima use offline monotone-stack/union-find queries.
   Floating logarithmic ratios are diagnostic only. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <time.h>
#define CAP 8192
typedef unsigned __int128 U;
static int64_t score[CAP],rmq[CAP];
static int horizon[CAP],head[CAP],linkq[CAP],parent[CAP],stack[CAP];
static int bitlen(U x){uint64_t hi=x>>64;return hi?128-__builtin_clzll(hi):64-__builtin_clzll((uint64_t)x);}
static int aval(U x){x++;uint64_t lo=x;return lo?__builtin_ctzll(lo):64+__builtin_ctzll((uint64_t)(x>>64));}
static int root(int a){int r=a;while(parent[r]!=r)r=parent[r];while(a!=r){int b=parent[a];parent[a]=r;a=b;}return r;}
static int64_t boundary(uint64_t n,int mode,int clock_extra,int *argt,int *end){
 U x=n,y=n+1;int d=0,L=0;const U umax=~(U)0;
 while(1){
  if(L>=CAP-1){fprintf(stderr,"trace cap n=%llu\n",(unsigned long long)n);exit(3);}
  int r=aval(x)-aval(y),ee=2*d+r;
  int64_t q2= mode!=1 ? 2*(int64_t)d*d+2*(int64_t)d*r+(int64_t)r*r : ((int64_t)(ee<0?ee:0)*(ee<0?ee:0)+(int64_t)r*r)/2;
  /* mode=1 uses 4*Psi, scaled separately below to avoid half integers. */
  if(mode==1) q2=(int64_t)(ee<0?ee:0)*(ee<0?ee:0)+(int64_t)r*r;
  score[L]=q2-(mode==1?4:2)*L;
  horizon[L]=2*bitlen(x>y?x:y)+clock_extra*abs(d);
  if(mode && y<(U)n+1){score[L]=-(int64_t)(mode==1?4:2)*L;break;}
  if(x==y||(x<=2&&y<=2))break;
  if(x>(umax-1)/3||y>(umax-1)/3){fprintf(stderr,"arithmetic overflow\n");exit(4);}
  int qx=x&1,qy=y&1;d+=qx-qy;x=qx?(3*x+1)/2:x/2;y=qy?(3*y+1)/2:y/2;L++;
 }
 *end=L;
 for(int s=0;s<=L;s++){head[s]=-1;parent[s]=s;}
 for(int t=0;t<=L;t++){int R=t+horizon[t];if(R>L)R=L;linkq[t]=head[R];head[R]=t;}
 int top=0;
 for(int s=0;s<=L;s++){
  while(top&&score[stack[top-1]]<score[s])parent[stack[--top]]=s;
  stack[top++]=s;
  for(int t=head[s];t>=0;t=linkq[t])rmq[t]=score[root(t)];
 }
 int64_t best=0;*argt=-1;
 for(int t=0;t<L;t++){int64_t delta=rmq[t+1]-rmq[t];if(delta>best){best=delta;*argt=t;}}
 return best;
}
int main(int argc,char**argv){
 uint64_t N=argc>1?strtoull(argv[1],0,10):10000;
 int mode=argc>2?atoi(argv[2]):0,extra=argc>3?atoi(argv[3]):0;
 if(N<1||N>1000000000ULL||(mode!=0&&mode!=2)||(extra!=0&&extra!=2)){
  fprintf(stderr,"requires 1<=N<=10^9, mode 0 or 2, extra 0 or 2\n");return 2;
 }
 int64_t record=-1;double best1=0,best2=0;uint64_t a1=0,a2=0;
 clock_t began=clock();
 for(uint64_t n=1;n<=N;n++){
  int t,end;int64_t val=boundary(n,mode,extra,&t,&end);
  if(val>record){
   record=val;double b=(double)val/(mode==1?4:2);
   double l=log((double)n+1);double rat1=b/l,rat2=b/(l*l);
   if(rat1>best1){best1=rat1;a1=n;}if(rat2>best2){best2=rat2;a2=n;}
   printf("n=%llu B=%.2f t=%d end=%d B/log(n+1)=%.9f B/log(n+1)^2=%.9f\n",(unsigned long long)n,b,t,end,rat1,rat2);fflush(stdout);
  }
 }
 printf("DONE N=%llu mode=%d extra=%d maxB=%.2f ratio1=%.12f at %llu ratio2=%.12f at %llu cpu=%.3f\n",(unsigned long long)N,mode,extra,(double)record/(mode==1?4:2),best1,(unsigned long long)a1,best2,(unsigned long long)a2,(double)(clock()-began)/CLOCKS_PER_SEC);
 return 0;
}
