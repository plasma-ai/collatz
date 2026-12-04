#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define CHECK(c) do { if (!(c)) { fprintf(stderr, "failed obligation at line %d\n", __LINE__); exit(1); } } while (0)

static uint64_t step(uint64_t x) {
    CHECK(x <= (UINT64_MAX-1)/3);
    return (x&1) ? (3*x+1)/2 : x/2;
}
int main(int argc, char **argv) {
    CHECK(argc==2);
    int J=atoi(argv[1]);
    CHECK(J==20 || J==24);
    uint64_t N=UINT64_C(1)<<J, H=UINT64_C(1)<<(3*J/2);
    uint64_t p=J==20 ? 931999 : 16348007;
    uint64_t *M=calloc(N+1,sizeof(uint64_t));
    CHECK(M); M[1]=2;
    for(uint64_t y=2;y<=N;++y) {
        uint64_t x=y,m=y,t=0;
        do { x=step(x); if(x>m) m=x; CHECK(++t<100000); } while(x>=y);
        M[y]=m>M[x]?m:M[x];
    }
    uint64_t hist[1000]={0}, count=0, all=0;
    puts("source,last_exit,excursions_before_p,max_before_p,steps_to_p");
    for(uint64_t y=1;y<=N;++y) {
        if(M[y]<=H) continue;
        ++all;
        uint64_t x=y,last=y,m=y,t=0,e=0,pe=0,pm=0,pt=0;
        int met=0;
        while(x<=H) {
            if(x<=N) last=x;
            if(x==p) {met=1;pe=e;pm=m;pt=t;}
            uint64_t z=step(x);
            if(x<=N && z>N) ++e;
            x=z; if(x>m)m=x; ++t;
            CHECK(t<100000);
        }
        if(last!=p)continue;
        CHECK(met && pe<1000);
        ++count; ++hist[pe];
        printf("%" PRIu64 ",%" PRIu64 ",%" PRIu64 ",%" PRIu64 ",%" PRIu64 "\n",y,p,pe,pm,pt);
    }
    fprintf(stderr,"N=%" PRIu64 " H=%" PRIu64 " p=%" PRIu64 " all=%" PRIu64 " tree=%" PRIu64 "\n",N,H,p,all,count);
    for(int j=0;j<1000;++j)if(hist[j])fprintf(stderr,"excursions=%d count=%" PRIu64 "\n",j,hist[j]);
    free(M);
    return 0;
}
