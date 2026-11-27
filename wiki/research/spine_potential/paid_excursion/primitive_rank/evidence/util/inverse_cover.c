// Exact endpoint-cylinder union for all live forward words with <=20 odd steps.
// A little-endian ternary trie stores a prefix-free cylinder cover; each node
// is a residue modulo 3^depth. Integer arithmetic only; <1 GiB at this scope.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef unsigned __int128 u128;
typedef struct {uint32_t child[3]; unsigned char full;} Node;
static Node *nodes;
static size_t used=1, capacity=1024;
static uint64_t p3[21], invq[21][33], words[21], novel[21];
static int limit;

static uint32_t alloc_node(void){
    if(used==capacity){
        capacity*=2; nodes=realloc(nodes,capacity*sizeof(*nodes));
        if(!nodes){fprintf(stderr,"allocation failure\n");exit(1);}
    }
    nodes[used]=(Node){{0,0,0},0};
    return (uint32_t)used++;
}
static int insert(uint32_t id, uint64_t residue, int depth){
    if(nodes[id].full)return 0;
    if(!depth){nodes[id].full=1;return 1;}
    int digit=residue%3;
    uint32_t child=nodes[id].child[digit];
    if(!child){child=alloc_node();nodes[id].child[digit]=child;}
    int changed=insert(child,residue/3,depth-1);
    int full=1;
    for(int d=0;d<3;d++){
        uint32_t c=nodes[id].child[d];
        if(!c || !nodes[c].full)full=0;
    }
    if(full)nodes[id].full=1;
    return changed;
}
static uint64_t count(uint32_t id,int depth){
    if(nodes[id].full)return p3[limit-depth];
    uint64_t total=0;
    for(int d=0;d<3;d++)if(nodes[id].child[d])total+=count(nodes[id].child[d],depth+1);
    return total;
}
static int contains(uint64_t residue){
    uint32_t id=0;
    for(int d=0;d<=limit;d++){
        if(nodes[id].full)return 1;
        id=nodes[id].child[residue%3];residue/=3;
        if(!id)return 0;
    }
    return 0;
}
static void dfs(int k,int o,uint64_t q,uint64_t p,uint64_t b){
    if(k){
        uint64_t r=(uint64_t)((u128)b*invq[o][k]%p);
        words[o]++; novel[o]+=insert(0,r,o);
    }
    if(o<limit)dfs(k+1,o+1,2*q,3*p,3*b+q);
    if(p>2*q)dfs(k+1,o,2*q,p,b);
}
int main(int argc,char **argv){
    limit=argc>1?atoi(argv[1]):20;
    if(limit<1 || limit>20)return 1;
    nodes=calloc(capacity,sizeof(*nodes));
    if(!nodes)return 1;
    p3[0]=1;for(int o=1;o<=20;o++)p3[o]=3*p3[o-1];
    for(int o=1;o<=20;o++){
        invq[o][0]=1;
        for(int k=1;k<33;k++)invq[o][k]=(uint64_t)((u128)invq[o][k-1]*((p3[o]+1)/2)%p3[o]);
    }
    dfs(0,0,1,1,0);
    printf("odd_limit=%d covered=%llu modulus=%llu units=%llu nodes=%zu bytes=%zu\n",
      limit,(unsigned long long)count(0,0),(unsigned long long)p3[limit],
      (unsigned long long)(2*p3[limit-1]),used,capacity*sizeof(*nodes));
    for(int o=1;o<=limit;o++)printf("o=%d words=%llu inserted=%llu\n",o,
       (unsigned long long)words[o],(unsigned long long)novel[o]);
    printf("uncovered_units_below_300:");
    for(int m=1;m<300;m++)if(m%3 && !contains(m))printf(" %d",m);
    printf("\n");
    free(nodes);return 0;
}
