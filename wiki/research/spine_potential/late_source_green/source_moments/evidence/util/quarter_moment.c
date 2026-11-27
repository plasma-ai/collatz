/* Reprice the declared original source panel; no new source domain.
   Integer trajectories, floating moment diagnostics. All heads run to exit. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define NG 4096
static double V[26][NG][2], W[26], E[26][2];
static unsigned mg[26];
static uint64_t win(uint64_t x, double *lg) {
  unsigned h=63-__builtin_clzll(x),o=0;if(!h)h=1;
  for(unsigned j=0;j<h;j++) {
    if(x&1){if(x>(UINT64_MAX-1)/3){fputs("overflow\n",stderr);exit(1);}x=(3*x+1)/2;o++;}
    else x/=2;
  }
  *lg=o*log(3.)-h*log(2.);return x;
}
int main(int argc,char **argv) {
  if(argc!=2)return 2;int n=atoi(argv[1]);if(n<8||n>25)return 2;
  const double qs[2]={1.75,2.};
  for(uint64_t z=2;z<(1ULL<<n);z++) {
    unsigned H=63-__builtin_clzll(z),v=0,g=0;
    uint64_t t=z+1;while(t%3==0){v++;t/=3;}
    double w=exp2(1.4*v)*pow((double)(z+1),-1.75),lg=0,aa=0;W[H]+=w;
    uint64_t x=z;
    while(x>z/2) {
      if(g+2>=NG){fputs("unpaid head or boundary overflow\n",stderr);return 1;}
      if(g>=3)aa+=exp(.35*lg);
      for(unsigned k=0;k<2;k++)V[H][g][k]+=w*exp(.35*qs[k]*lg);
      if(g>mg[H])mg[H]=g;
      double dl;x=win(x,&dl);lg+=dl;g++;
    }
    for(unsigned k=0;k<2;k++)E[H][k]+=w*pow(aa,qs[k]);
  }
  printf("# exact integer heads; floating powers; original sources 2<=z<2^%d\n",n);
  for(unsigned H=4;H<(unsigned)n;H++)for(unsigned k=0;k<2;k++) {
    double Q=0,S=0,rat=0;unsigned age=0;
    for(unsigned g=0;g<=mg[H];g++) {
      double theta=pow((g+64.)/64.,2),d=V[H][g+2][k]-.8*V[H][g][k];
      if(d>0)Q+=theta*d;S+=theta*V[H][g][k];
      if(V[H][g][k]>0&&V[H][g+2][k]/V[H][g][k]>rat){rat=V[H][g+2][k]/V[H][g][k];age=g;}
    }
    printf("H %u q %.2f gamma_max %u Q/W %.17g S/W %.17g V1/W %.17g M %.17g max_two %.17g age %u\n",
      H,qs[k],mg[H]+1,Q/W[H],S/W[H],V[H][1][k]/W[H],pow(E[H][k]/W[H],1/qs[k]),rat,age);
  }
  return 0;
}
