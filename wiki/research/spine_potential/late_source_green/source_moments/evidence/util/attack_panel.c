/* Compute the declared source panel. Every source keeps its original weight.
   Exact uint64_t paths; floating fractional powers are diagnostics only. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define NH 26
#define NG 4096
static uint64_t win(uint64_t x, double *lg) {
  unsigned h=63-__builtin_clzll(x);if(!h)h=1;unsigned o=0;
  for(unsigned j=0;j<h;j++) {
    if(x&1) { if(x>(UINT64_MAX-1)/3){fputs("overflow\n",stderr);exit(1);}x=(3*x+1)/2;o++; }
    else x/=2;
  }
  *lg=o*log(3.)-h*log(2.);return x;
}
static double seed(uint64_t m,unsigned *v) {
  uint64_t y=m+1;*v=0;while(y%3==0){y/=3;(*v)++;}
  return exp2(1.4*(*v))*pow((double)(m+1),-1.75);
}
static double DK[NH][NH][32], DI[NH][NH][32];
static double V[NH][NG][3], F[NH][NG], I[NH][NG], Dp[NH][NG];
int main(int argc,char **argv) {
  if(argc!=2)return 2;int n=atoi(argv[1]);if(n<8||n>25)return 2;
  uint64_t N=1ULL<<n;
  uint32_t *L=calloc(N,sizeof(*L));double *fac=calloc(N,sizeof(*fac));
  double *w=calloc(N,sizeof(*w)),*b=calloc(N,sizeof(*b)),*bb=calloc(N,sizeof(*bb));
  if(!L||!fac||!w||!b||!bb)return 1;
  for(uint64_t z=2;z<N;z++) {
    unsigned v;w[z]=seed(z,&v);b[z]=w[z];
    /* Exact spike test 3^(2v)>=z+1, with all sources retained separately. */
    __uint128_t p=1;for(unsigned j=0;j<2*v;j++)p*=3;
    if(p<z+1)bb[z]=w[z];
    uint64_t x=z;double lg=0;unsigned g=0;
    do { double d;x=win(x,&d);lg+=d;if(++g==NG){fputs("unpaid head\n",stderr);return 1;} } while(x>z/2);
    L[z]=(uint32_t)x;fac[z]=exp(.35*lg);
    if(x*2>z||fac[z]>pow(.5,.35)*(1+1e-12)){fputs("reset failed\n",stderr);return 1;}
  }
  for(uint64_t z=N-1;z>=2;z--){b[L[z]]+=b[z]*fac[z];bb[L[z]]+=bb[z]*fac[z];}
  unsigned mg[NH]={0};double W[NH]={0},J[NH]={0},E2[NH]={0},maxR[NH]={0},maxRb[NH]={0};uint64_t arg[NH]={0},argb[NH]={0};
  for(uint64_t z=2;z<N;z++) {
    unsigned H=63-__builtin_clzll(z),v;seed(z,&v);W[H]+=w[z];
    double rr=(b[z]-w[z])/w[z];if(rr>maxR[H]){maxR[H]=rr;arg[H]=z;}
    __uint128_t p=1;for(unsigned j=0;j<2*v;j++)p*=3;
    double bulk_fresh=p<z+1?w[z]:0,rb=(bb[z]-bulk_fresh)/w[z];if(rb>maxRb[H]){maxRb[H]=rb;argb[H]=z;}
    uint64_t x=z;double lg=0,aa=0;unsigned g=0;
    while(x>z/2) {
      double s=exp(.35*lg);F[H][g]+=w[z]*s;I[H][g]+=(b[z]-w[z])*s;
      V[H][g][0]+=w[z]*pow(s,1.5);V[H][g][1]+=w[z]*s*s;V[H][g][2]+=w[z]*pow(s,8);
      if(g>=3)aa+=s;
      double dl;uint64_t y=win(x,&dl);double d=s*((y>z/2?exp(.35*dl):0)-.8);
      if(d>Dp[H][g])Dp[H][g]=d;
      x=y;lg+=dl;if(g>mg[H])mg[H]=g;if(++g==NG)return 1;
    }
    J[H]+=b[z]*aa;E2[H]+=w[z]*aa*aa;
  }
  /* Exact original-band and reset-depth partitions of the signed adjoint. */
  const uint64_t Z=1ULL<<17;double *droot=calloc(Z*32,sizeof(double));if(!droot)return 1;
  for(uint64_t z=1ULL<<12;z<Z;z++){
    uint64_t x=z;double lg=0;unsigned g=0;
    while(x>z/2){double dl;uint64_t y=win(x,&dl);
      if(g>=32){fputs("droot age guard\n",stderr);return 1;}
      droot[z*32+g]=exp(.35*lg)*((y>z/2?exp(.35*dl):0)-.8);
      x=y;lg+=dl;g++;
    }
  }
  for(uint64_t m=2;m<N;m++){
    uint64_t z=m;double price=w[m];unsigned depth=0,K=63-__builtin_clzll(m);
    while(z>=1ULL<<12){unsigned H=63-__builtin_clzll(z);
      if(H<17)for(unsigned g=0;g<32;g++){
        double term=price*droot[z*32+g];DK[K][H][g]+=term;DI[depth][H][g]+=term;
      }
      price*=fac[z];z=L[z];depth++;
    }
  }
  for(int H=12;H<=16;H++)for(unsigned g=0;g<=mg[H];g++){
    for(int K=H+1;K<n;K++)if(DK[K][H][g]>1e-20)printf("POS_K %d %u %d %.17g\n",H,g,K,DK[K][H][g]);
    for(int i=1;i<n;i++)if(DI[i][H][g]>1e-20)printf("POS_DEPTH %d %u %d %.17g\n",H,g,i,DI[i][H][g]);
  }
  free(droot);
  printf("# actual originals 2<=m<2^%d, no omitted ancestry counted; paths exact, powers floating\n",n);
  for(int H=4;H<n;H++) {
    double rat[3]={0};unsigned ages[3]={0};
    for(unsigned g=0;g<mg[H];g++)for(int k=0;k<3;k++)if(V[H][g+1][k]/V[H][g][k]>rat[k]){rat[k]=V[H][g+1][k]/V[H][g][k];ages[k]=g;}
    printf("B %d J %.12g I/w %.9g %llu Ibulk/w %.9g %llu q1.5 %.9g@%u q2 %.9g@%u q8 %.9g@%u gamma_max %u\n",H,J[H],maxR[H],(unsigned long long)arg[H],maxRb[H],(unsigned long long)argb[H],rat[0],ages[0],rat[1],ages[1],rat[2],ages[2],mg[H]+1);
    if(mg[H]+2>=NG){fputs("moment boundary overflow\n",stderr);return 1;}
    double qp=0,tw=0,age_energy=0;
    for(unsigned g=0;g<=mg[H];g++) {
      double dv=V[H][g+2][1]-.8*V[H][g][1];if(dv>0)qp+=pow(1.05,g)*dv;
      if(V[H][g][1]>0&&V[H][g+2][1]/V[H][g][1]>tw)tw=V[H][g+2][1]/V[H][g][1];
      age_energy+=pow(1.05,g)*V[H][g][1];
    }
    printf("REPAIR %d Q/W %.17g max_two %.17g M2 %.17g weighted_energy/W %.17g\n",H,qp/W[H],tw,sqrt(E2[H]/W[H]),age_energy/W[H]);
    if(H>=12&&H<=16)for(unsigned g=0;g<=mg[H];g++) {
      double df=F[H][g+1]-.8*F[H][g],di=I[H][g+1]-.8*I[H][g];
      printf("D %d %u %.17g %.17g %.17g %.17g %.17g\n",H,g,df,di,df+di,Dp[H][g],F[H][g]+I[H][g]);
    }
  }
  free(L);free(fac);free(w);free(b);free(bb);return 0;
}
