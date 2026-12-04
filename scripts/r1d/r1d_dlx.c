/* R1-D: Exact Cover (Algorithmus X, Dancing Links) der nicht konstanten Tripelobjekte
 * durch nicht konstante Woerter in {0..q-1}^k. Eigenstaendig, ohne Bezug zur SAT-Kodierung.
 * Spaltenwahl: kleinste Spalte (MRV). Vollstaendig, keine Heuristik.
 * Aufruf: r1d_dlx q k [--fix w1,w2,...] [--all] [--limit SEK] [--out F.txt]
 *   --fix: diese Woerter werden vorab gewaehlt (Fall einer Fallunterscheidung).
 *   --all: alle Loesungen zaehlen (sonst Abbruch bei erster).
 * Ausgabe: RESULT SAT|UNSAT|TIMEOUT nodes=.. sols=..  ; Exit 10 SAT, 20 UNSAT, 0 TIMEOUT */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <signal.h>

static int q, k, NW, NO;
static int *L, *R, *U, *D, *C, *ROW, *S; /* Knoten; 0 = Wurzel, 1..NO = Spaltenkoepfe */
static int nn;
static long long nodes = 0, sols = 0;
static int stack[100000], depth = 0;
static int all = 0; static double limit = 1e18; static clock_t t0;
static char *outpath = NULL; static int timed_out = 0;
static int *wordrow; /* Woerter als Zifferncodes */
static int tri[64][3], ntri;
static int objid(int j, int a, int b, int c){ return 1 + j*q*q*q + (a*q+b)*q + c; }

static void cover(int c){ L[R[c]]=L[c]; R[L[c]]=R[c];
  for(int i=D[c];i!=c;i=D[i]) for(int j=R[i];j!=i;j=R[j]){ U[D[j]]=U[j]; D[U[j]]=D[j]; S[C[j]]--; } }
static void uncover(int c){ for(int i=U[c];i!=c;i=U[i]) for(int j=L[i];j!=i;j=L[j]){ S[C[j]]++; U[D[j]]=j; D[U[j]]=j; }
  L[R[c]]=c; R[L[c]]=c; }

static void digits(int w, int *x){ for(int i=k-1;i>=0;i--){ x[i]=w%q; w/=q; } }
static void record(void){
  if(!outpath) return; FILE *f=fopen(outpath,"w"); int x[32];
  for(int s=0;s<depth;s++){ digits(wordrow[ROW[stack[s]]],x); for(int i=0;i<k;i++) fprintf(f,i?" %d":"%d",x[i]); fprintf(f,"\n"); }
  fclose(f);
}
static int search(void){
  nodes++;
  if((nodes&0xFF)==0 && (double)(clock()-t0)/CLOCKS_PER_SEC > limit){ timed_out=1; return 1; }
  if(R[0]==0){ sols++; if(sols==1) record(); return !all; }
  int c=R[0], best=S[c];
  for(int j=R[c];j!=0;j=R[j]) if(S[j]<best){best=S[j];c=j;}
  if(best==0) return 0;
  cover(c);
  for(int r=D[c];r!=c;r=D[r]){
    stack[depth++]=r;
    for(int j=R[r];j!=r;j=R[j]) cover(C[j]);
    int stop=search();
    for(int j=L[r];j!=r;j=L[j]) uncover(C[j]);
    depth--;
    if(stop){ uncover(c); return 1; }
  }
  uncover(c); return 0;
}
int main(int argc,char**argv){
  q=atoi(argv[1]); k=atoi(argv[2]); char *fix=NULL;
  for(int i=3;i<argc;i++){ if(!strcmp(argv[i],"--fix")) fix=argv[++i]; else if(!strcmp(argv[i],"--all")) all=1;
    else if(!strcmp(argv[i],"--limit")) limit=atof(argv[++i]); else if(!strcmp(argv[i],"--out")) outpath=argv[++i]; }
  ntri=0; for(int a=0;a<k;a++)for(int b=a+1;b<k;b++)for(int c=b+1;c<k;c++){tri[ntri][0]=a;tri[ntri][1]=b;tri[ntri][2]=c;ntri++;}
  int qk=1; for(int i=0;i<k;i++) qk*=q;
  int NOmax=ntri*q*q*q; /* inkl. konstanter Indizes, die nie benutzt werden */
  long cap = 1 + NOmax + (long)qk*ntri + 10;
  L=malloc(cap*4);R=malloc(cap*4);U=malloc(cap*4);D=malloc(cap*4);C=malloc(cap*4);ROW=malloc(cap*4);S=calloc(NOmax+1,4);
  wordrow=malloc(qk*4);
  /* Spaltenkoepfe nur fuer nicht konstante Objekte verketten */
  L[0]=R[0]=0; int last=0; NO=0;
  for(int c=1;c<=NOmax;c++){ U[c]=D[c]=c; C[c]=c; }
  for(int j=0;j<ntri;j++)for(int a=0;a<q;a++)for(int b=0;b<q;b++)for(int cc=0;cc<q;cc++){
    if(a==b&&b==cc) continue; int c=objid(j,a,b,cc); R[last]=c; L[c]=last; last=c; NO++; }
  R[last]=0; L[0]=last; nn=NOmax+1;
  int x[32]; NW=0;
  for(int w=0;w<qk;w++){ digits(w,x); int cst=1; for(int i=1;i<k;i++) if(x[i]!=x[0]) cst=0; if(cst) continue;
    wordrow[NW]=w; int first=-1;
    for(int j=0;j<ntri;j++){ int a=x[tri[j][0]],b=x[tri[j][1]],c=x[tri[j][2]]; if(a==b&&b==c) continue;
      int col=objid(j,a,b,c), n=nn++; C[n]=col; ROW[n]=NW; U[n]=U[col]; D[n]=col; D[U[col]]=n; U[col]=n; S[col]++;
      if(first<0){first=n;L[n]=R[n]=n;} else { R[n]=first; L[n]=L[first]; R[L[first]]=n; L[first]=n; } }
    NW++; }
  fprintf(stderr,"q=%d k=%d objects=%d words=%d nodes_in_matrix=%d\n",q,k,NO,NW,nn);
  t0=clock();
  if(fix){ char *tok=strtok(fix,",");
    while(tok){ int w=0; for(char*p=tok;*p;p++) w=w*q+(*p-'0');
      int found=-1; for(int i=0;i<NW;i++) if(wordrow[i]==w) found=i;
      if(found<0){fprintf(stderr,"fix-Wort ungueltig\n");return 2;}
      /* Zeilenknoten suchen; alle Spalten muessen noch aktiv sein */
      int r=-1; for(int n=NOmax+1;n<nn;n++) if(ROW[n]==found){r=n;break;}
      for(int j=r;;){ int c=C[j]; int act=0; for(int h=R[0];h!=0;h=R[h]) if(h==c){act=1;break;}
        if(!act){ printf("RESULT UNSAT nodes=0 sols=0 (fix-Woerter kollidieren)\n"); return 20; }
        j=R[j]; if(j==r) break; }
      /* die Zeile muss noch in ihren Spalten stehen (nicht durch frueheren fix entfernt) */
      int alive=0; for(int i=D[C[r]];i!=C[r];i=D[i]) if(i==r) alive=1;
      if(!alive){ printf("RESULT UNSAT nodes=0 sols=0 (fix-Woerter kollidieren)\n"); return 20; }
      stack[depth++]=r; cover(C[r]); for(int j=R[r];j!=r;j=R[j]) cover(C[j]);
      tok=strtok(NULL,","); } }
  search();
  double el=(double)(clock()-t0)/CLOCKS_PER_SEC;
  if(timed_out){ printf("RESULT TIMEOUT nodes=%lld sols=%lld time=%.1f\n",nodes,sols,el); return 0; }
  printf("RESULT %s nodes=%lld sols=%lld time=%.2f\n", sols?"SAT":"UNSAT", nodes, sols, el);
  return sols?10:20;
}
