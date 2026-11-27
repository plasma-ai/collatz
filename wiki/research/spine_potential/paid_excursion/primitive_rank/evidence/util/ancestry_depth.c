// Complete finite primitive-record graph for all endpoints <=N, provided every
// source <=N dips before CAP and no overflow occurs. Each primitive edge n->m
// is a live prefix with final coefficient below every nonempty proper prefix.
// Since m>n, ascending n is a topological ordering. Exact signs use an omin
// table, separately certified by rank_checks.py for all u<=4000.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned __int128 u128;
static int v2(uint64_t x){return __builtin_ctzll(x);}
static int v3(uint64_t x){int v=0;while(x%3==0){v++;x/=3;}return v;}
int main(int argc,char**argv){
  uint64_t N=argc>1?strtoull(argv[1],0,10):1048576;
  enum { CAP=4000 };
  unsigned *depth=calloc(N+1,sizeof(*depth));
  uint64_t *parent=calloc(N+1,sizeof(*parent));
  unsigned *edge_time=calloc(N+1,sizeof(*edge_time));
  if(!depth||!parent||!edge_time)return 1;
  int omin[CAP+1];for(int u=0;u<=CAP;u++)omin[u]=(int)ceil(u*log(2)/log(3)-1e-12);
  if(argc>3){
    FILE *table=fopen(argv[3],"w");if(!table)return 5;
    for(int u=1;u<=CAP;u++)fprintf(table,"%d,%d\n",u,omin[u]);
    fclose(table);
  }
  uint64_t capped=0,overflow=0,edges=0,bestm=0,rank_price_bad=0;
  double best=0;unsigned maxdepth=0;
  uint64_t narrow_n=0,narrow_m=0;int narrow_u=0,narrow_o=0;double narrow_ratio=2;
  for(uint64_t n=1;n<=N;n++){
    u128 x=n;int o=0,ru=0,ro=0;
    for(int u=1;u<=CAP;u++){
      if(x&1){if(x>((u128)1<<120)){overflow++;break;}x=(3*x+1)>>1;o++;}else x>>=1;
      if(o<omin[u])break;
      int record=(u==1)||(o-ro<omin[u-ru]);
      if(record){
        ru=u;ro=o;
        if(x<=N){
          uint64_t m=(uint64_t)x;
          if(m<=n){fprintf(stderr,"bad edge\n");return 2;}
          edges++;
          if(depth[n]+1>depth[m]){depth[m]=depth[n]+1;parent[m]=n;edge_time[m]=u;}
          if(v2(n+1)==v2(m+1)&&v3(n+1)==v3(m+1)){
            double ratio=(double)(m+1)/(n+1);
            if(ratio<narrow_ratio){narrow_ratio=ratio;narrow_n=n;narrow_m=m;narrow_u=u;narrow_o=o;}
          }
        }
      }
      if(u==CAP)capped++;
    }
    double ratio=depth[n]/log((double)n+1);
    if(ratio>best){best=ratio;bestm=n;}
    if(depth[n]>maxdepth)maxdepth=depth[n];
    if(depth[n]>35){fprintf(stderr,"rank exact arithmetic capacity\n");return 4;}
    u128 p8=1,p5=1;
    for(unsigned j=0;j<depth[n];j++){p8*=8;p5*=5;}
    if(p8>p5*(n+1))rank_price_bad++;
  }
  printf("N=%llu edges=%llu capped=%llu overflow=%llu max_depth=%u max_D_over_log=%.12f at %llu\n",
    (unsigned long long)N,(unsigned long long)edges,(unsigned long long)capped,
    (unsigned long long)overflow,maxdepth,best,(unsigned long long)bestm);
  printf("largest_ratio_chain (endpoint,depth,parent,edge_time):\n");
  for(uint64_t m=bestm;parent[m];m=parent[m])printf("%llu %u %llu %u\n",
    (unsigned long long)m,depth[m],(unsigned long long)parent[m],edge_time[m]);
  printf("same_v2_v3 narrow edge n=%llu m=%llu u=%d o=%d height_ratio=%.12f\n",
    (unsigned long long)narrow_n,(unsigned long long)narrow_m,narrow_u,narrow_o,narrow_ratio);
  printf("exact (8/5)^D <= m+1 violations=%llu\n",(unsigned long long)rank_price_bad);
  if(argc>2){
    FILE *out=fopen(argv[2],"w");if(!out)return 5;
    for(uint64_t m=1;m<=N;m++)fprintf(out,"%llu,%u\n",(unsigned long long)m,depth[m]);
    fclose(out);
  }
  free(depth);free(parent);free(edge_time);
  return capped||overflow?3:0;
}
