/* Native census with one-step merger opportunities.  For odd x of height h,
   d(x)=first block j with B^j(x)<x; m(x)=first block j during which some odd
   iterate y arises with odd valuation v>=3 and 2y-1<3x, so p=(2y-1)/3<x is an
   odd integer with S(p)=y.  Output N_j=#{d>j}, M_j=#{d>j and m>j}. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
#define JMAX 24
static int bitlen(u128 y){ int b=0; while(y>>b) b++; return b; }
static u128 block(u128 y,u128 x,int*opp){
  if(y==1) return 1;
  int H=bitlen(y)-1; int A=0; u128 n=y;
  for(;;){
    if((n>>120)!=0){ fprintf(stderr,"overflow\n"); exit(3); }
    n=3*n+1; int v=0; while(!(n&1)){ n>>=1; v++; }
    A+=v;
    if((v&1) && v>=3 && 2*n-1<3*x) *opp=1;
    if(n==1 || A>H) return n;
  }
}
int main(int argc,char**argv){
  if(argc!=2){ fprintf(stderr,"usage: merger_census HEIGHT\n"); return 2; }
  char *end=NULL; long parsed=strtol(argv[1],&end,10);
  if(*end || parsed<1 || parsed>40){ fprintf(stderr,"HEIGHT must be 1..40\n"); return 2; }
  int h=(int)parsed;
  uint64_t lo=(uint64_t)1<<h, hi=(uint64_t)1<<(h+1);
  static uint64_t N[JMAX+2], M[JMAX+2];
  for(uint64_t x=lo+1; x<hi; x+=2){
    u128 y=x; int j=0, opp=0, merged=0;
    N[0]++; M[0]++;
    while(j<JMAX){
      y=block(y,x,&opp); j++;
      if(y<(u128)x) break;
      if(opp) merged=1;
      N[j]++; if(!merged) M[j]++;
    }
  }
  printf("{\"h\":%d,\"N\":[",h); for(int j=0;j<=JMAX;j++) printf("%s%llu",j?",":"",(unsigned long long)N[j]);
  printf("],\"M\":["); for(int j=0;j<=JMAX;j++) printf("%s%llu",j?",":"",(unsigned long long)M[j]); printf("]}\n");
}
