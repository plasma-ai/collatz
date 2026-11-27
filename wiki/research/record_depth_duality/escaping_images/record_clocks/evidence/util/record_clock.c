/* Exact first-record renewal and all-start record-clock first test.
   Usage: record_clock Q [full]. Every start 1 <= x < 2^Q.
   The optional full extension is accepted only if every boundary path reaches
   1 within the explicit step/uint64 caps; otherwise the run fails. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <inttypes.h>

typedef struct { double ratio; uint64_t source, record, time, parent; } Best;
static void test(Best *b, uint64_t source, uint64_t record,
                 uint64_t time, uint64_t parent) {
    double r = time / log2((double)record);
    if (r > b->ratio) *b = (Best){r,source,record,time,parent};
}
static uint64_t step(uint64_t x) {
    if (x > (UINT64_MAX-1)/3) { fprintf(stderr,"uint64 cap\n"); exit(2); }
    return (x&1) ? (3*x+1)/2 : x/2;
}
static void out(const char *name, Best b) {
    printf("%s ratio=%.12f source=%"PRIu64" record=%"PRIu64
           " time=%"PRIu64" previous=%"PRIu64"\n",
           name,b.ratio,b.source,b.record,b.time,b.parent);
}
int main(int argc, char **argv) {
    if (argc<2) return 2;
    unsigned q = atoi(argv[1]);
    if (q<2 || q>27) return 2;
    uint64_t n=1ULL<<q, lim=3*n/2+2;
    uint32_t *next=calloc(n,sizeof(*next)), *len=calloc(n,sizeof(*len));
    uint32_t *d=calloc(lim,sizeof(*d)), *src=calloc(lim,sizeof(*src));
    if (!next || !len || !d || !src) return 3;
    Best local[3]={{0}}, local9[9]={{0}}, record={0}, cut={0}, inside={0};
    Best incoming[4]={{0}}, joint[4]={{0}};
    const unsigned threshold[4]={1,2,4,6};
    uint64_t slow_count[4]={0};
    uint32_t h[32]={0}, hs[32]={0}, hr[32]={0};
    uint64_t edges=0, record_edges=0;
    for (uint64_t r=1; r<n; ++r) {
        if (!src[r]) src[r]=r;
        if (r>1) test(&inside,src[r],r,d[r],0);
        uint64_t v=step(r), t=1;
        while (v<r && next[v]) { t+=len[v]; v=next[v]; }
        if (v<=r) continue;
        if (t>UINT32_MAX || d[r]+t>UINT32_MAX || v>=lim) return 4;
        next[r]=v; len[r]=t; ++edges;
        if (r>1) {
            test(&local[r%3],r,r,t,v);
            test(&local9[r%9],r,r,t,v);
        }
        if ((r%9==2 || r%9==5) && d[r]!=1) return 6;
        if (r%3==2) for (unsigned j=0;j<4;++j) {
            if (t>=threshold[j]*log2((double)r)) {
                ++slow_count[j];
                test(&incoming[j],src[r],r,d[r],t);
                test(&joint[j],src[r],v,d[r]+t,r);
            }
        }
        if (r==3644 || r==4580 || r==15580580)
            printf("pair source=%u root=%"PRIu64" depth=%u delay=%"PRIu64
                   " next=%"PRIu64"\n",src[r],r,d[r],t,v);
        if (r%3==2) ++record_edges;
        if (d[r]+t>d[v]) { d[v]=d[r]+t; src[v]=src[r]; }
        test(&record,src[r],v,d[r]+t,r);
        test(&cut,src[r],r+1,d[r]+t,r);
        unsigned k=64-__builtin_clzll(r);
        if (k<=q && (1ULL<<k)<=v && d[r]+t>h[k]) {
            h[k]=d[r]+t; hs[k]=src[r]; hr[k]=v;
        }
    }
    printf("Q=%u starts=%"PRIu64" edges=%"PRIu64" record_type_edges=%"PRIu64"\n",
           q,n-1,edges,record_edges);
    for (unsigned k=2;k<=q;++k)
        printf("H q=%u time=%u source=%u exit=%u\n",k,h[k],hs[k],hr[k]);
    for (unsigned j=0;j<3;++j) { char tag[24]; snprintf(tag,24,"local_mod_%u",j); out(tag,local[j]); }
    for (unsigned j=2;j<9;j+=3) { char tag[24]; snprintf(tag,24,"local_mod9_%u",j); out(tag,local9[j]); }
    for (unsigned j=0;j<4;++j) {
        char tag[48];
        printf("slow_threshold=%u count=%"PRIu64"\n",threshold[j],slow_count[j]);
        snprintf(tag,48,"slow_%u_max_incoming",threshold[j]);out(tag,incoming[j]);
        snprintf(tag,48,"slow_%u_max_joint",threshold[j]);out(tag,joint[j]);
    }
    out("internal_record_max",inside); out("all_cutoff_max",cut); out("exit_record_max",record);
    if (argc>2) {
        uint64_t boundaries=0, max_steps=0, raw_steps=0;
        for (uint64_t r=n;r<lim;++r) if (d[r]) {
            ++boundaries;
            uint64_t v=r,t=d[r],m=r,previous=r;
            test(&record,src[r],v,t,0);
            while (v!=1) {
                if (v<n && next[v]) { t+=len[v]; v=next[v]; }
                else { v=step(v); ++t; ++raw_steps; }
                if (v>m) { previous=m; m=v; test(&record,src[r],m,t,previous); }
                if (t>1000000) { fprintf(stderr,"time cap at boundary %"PRIu64"\n",r); return 5; }
            }
            if (t>max_steps) max_steps=t;
        }
        printf("complete_extensions=%"PRIu64" max_total_steps=%"PRIu64" raw_steps=%"PRIu64"\n",
               boundaries,max_steps,raw_steps);
        out("full_orbit_record_max",record);
    }
    free(next);free(len);free(d);free(src);
    return 0;
}
