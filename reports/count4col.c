/* Reads plantri -a output (one triangulation per line: "n adjacency,lists" with letters a..z A..Z), counts proper 4-colourings
   P(G,4) by backtracking along a BFS order, prints for every n: number of graphs, max and min of P/24, and the adjacency of one maximiser.
   P/24 = number of edge 3-colourings of the dual cubic graph modulo S_3 (P/4 Tait colourings, divided by 6). */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#define MAXN 60
int n, adj[MAXN][MAXN], deg[MAXN], order[MAXN], col[MAXN];
long long cnt;
static int val(char c){ return (c>='a'&&c<='z') ? c-'a' : 26 + (c-'A'); }
static void rec(int i){
  if(i==n){ cnt++; return; }
  int v=order[i]; int used=0;
  for(int k=0;k<deg[v];k++){ int u=adj[v][k]; if(col[u]>=0) used|=1<<col[u]; }
  for(int c=0;c<4;c++) if(!(used>>c&1)){ col[v]=c; rec(i+1); col[v]=-1; }
}
int main(void){
  char line[4096]; int cur=-1; long long ng=0, mx=-1, mn=-1; char best[4096]="", worst[4096]="";
  while(fgets(line,sizeof line,stdin)){
    char *p=line; int nn=strtol(p,&p,10); if(nn<=0) continue;
    if(nn!=cur){ if(cur>0) printf("n=%d graphs=%lld max(P/24)=%lld min(P/24)=%lld\n  max: %s  min: %s",cur,ng,mx,mn,best,worst); cur=nn; ng=0; mx=-1; mn=-1; }
    n=nn; while(*p==' ') p++;
    memset(deg,0,sizeof deg); int v=0;
    for(char *q=p; *q && *q!='\n'; q++){ if(*q==','){v++;continue;} adj[v][deg[v]++]=val(*q); }
    /* BFS order from vertex 0 */
    int seen[MAXN]={0}, head=0, tail=0; order[tail++]=0; seen[0]=1;
    while(head<tail){ int x=order[head++]; for(int k=0;k<deg[x];k++){ int u=adj[x][k]; if(!seen[u]){seen[u]=1; order[tail++]=u;} } }
    for(int i=0;i<n;i++) col[i]=-1;
    cnt=0; col[0]=0; rec(1);                 /* colourings with vertex 0 fixed to colour 0 */
    long long P=4*cnt; if(P%24){ fprintf(stderr,"P=%lld not divisible by 24\n",P); return 1; }
    long long f=P/24; ng++;
    if(mx<0||f>mx){ mx=f; strncpy(best,p,sizeof best-1); }
    if(mn<0||f<mn){ mn=f; strncpy(worst,p,sizeof worst-1); }
  }
  if(cur>0) printf("n=%d graphs=%lld max(P/24)=%lld min(P/24)=%lld\n  max: %s  min: %s",cur,ng,mx,mn,best,worst);
  return 0;
}
