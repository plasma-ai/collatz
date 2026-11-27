// First test of additive digit potentials on actual primitive edges.
// A collision refutes every linear weighting of the tested features.
// The stopping table is the same separately exact-certified table as in
// ancestry_depth.c. Every reported edge is replayed in Python.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned __int128 u128;

static int same_features(uint64_t a, uint64_t b, unsigned base, unsigned k) {
  unsigned da[128],db[128], na=0,nb=0;
  while(a){da[na++]=a%base;a/=base;}
  while(b){db[nb++]=b%base;b/=base;}
  if(na!=nb)return 0;
  // Explicit boundary words, plus all ordinary overlapping k-grams.
  for(unsigned j=0;j+1<k && j<na;j++)
    if(da[j]!=db[j] || da[na-1-j]!=db[nb-1-j])return 0;
  if(na<k)return 1;
  int count[243]={0};
  for(unsigned i=0;i+k<=na;i++){
    unsigned va=0,vb=0;
    for(unsigned j=0;j<k;j++){va=base*va+da[i+j];vb=base*vb+db[i+j];}
    count[va]++;count[vb]--;
  }
  unsigned cap=1;for(unsigned j=0;j<k;j++)cap*=base;
  for(unsigned j=0;j<cap;j++)if(count[j])return 0;
  return 1;
}

int main(int argc,char **argv){
  uint64_t N=argc>1?strtoull(argv[1],0,10):1048576;
  enum{CAP=4000};
  int omin[CAP+1];
  for(int u=0;u<=CAP;u++)omin[u]=(int)ceil(u*log(2)/log(3)-1e-12);
  unsigned found[7][5]={{0}};
  uint64_t edges=0,capped=0,overflow=0;
  for(uint64_t n=1;n<=N;n+=2){
    u128 x=n;int o=0,ru=0,ro=0;
    for(int u=1;u<=CAP;u++){
      if(x&1){if(x>((u128)1<<120)){overflow++;break;}x=(3*x+1)>>1;o++;}
      else x>>=1;
      if(o<omin[u])break;
      if(u==1 || o-ro<omin[u-ru]){
        ru=u;ro=o;
        if(x<UINT64_MAX){
          uint64_t z=(uint64_t)x;edges++;
          for(unsigned k=1;k<=6;k++){
            if(!same_features(n+1,z+1,2,k))break;
            if(!found[k][0]){
              found[k][0]=1;
              printf("binary=%u ternary=0 n=%llu z=%llu u=%d o=%d\n",k,
                     (unsigned long long)n,(unsigned long long)z,u,o);
              fflush(stdout);
            }
            for(unsigned h=1;h<=4;h++){
              if(!same_features(n+1,z+1,3,h))break;
              if(!found[k][h]){
                found[k][h]=1;
                printf("binary=%u ternary=%u n=%llu z=%llu u=%d o=%d\n",k,h,
                       (unsigned long long)n,(unsigned long long)z,u,o);
                fflush(stdout);
              }
            }
          }
        }
      }
      if(u==CAP)capped++;
    }
  }
  printf("N=%llu edges=%llu capped=%llu overflow=%llu\n",
         (unsigned long long)N,(unsigned long long)edges,
         (unsigned long long)capped,(unsigned long long)overflow);
  return capped||overflow?3:0;
}
