/* ca3sa.c -- simulated annealing for strength-3 covering arrays with
 * incremental coverage counters (R1-BAUPLAN, 04.12.2026).
 *
 * Moves: pick an uncovered triple (J, abc), look at mutable rows compatible
 * with the frozen columns, evaluate the change "set row r on J to abc" for up
 * to S sampled rows, take the best, accept by Metropolis rule.
 * With --descend: whenever unc == 0, write the array, delete the mutable row
 * with fewest uniquely covered triples, continue.
 * Checkpoint: best (lowest unc) array of the current N every 60 s to
 * <out>.ckpt; restart with --in <out>.ckpt.
 *
 * Optional structure bias --bias w: cost = unc + w * (number of pair
 * occurrences beyond q on a != b), i.e. excess on different symbols is
 * penalised (structure of the fractional counter-construction).
 * --tbias w: cost += w * (excess on non-constant triples), i.e. pushes toward
 * the fractional pattern where only constant triples (a,a,a) are over-covered.
 *
 * --tabu L: always take the best move whose changed cells were not changed in
 * the last L moves (tabu search after Nurmela 2004).
 *
 * Build: cc -O2 -o ca3sa ca3sa.c -lm
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <stdint.h>

#define MAXK 16
#define MAXV 16
#define MAXN 4096

static int N, K, V, V3;
static uint8_t A[MAXN][MAXK];
static int tri[MAXK][MAXK][MAXK];
static int ntri;
static int *cnt;          /* ntri * V3 */
static int *upos;         /* position in uncovered list or -1 */
static int *ulist, ulen;
static int *pc;           /* pair counts: npair * V*V */
static int pairidx[MAXK][MAXK];
static int npair;
static long long diffex;  /* sum over pairs, a!=b of max(0, n-q) */
static double bias = 0.0;
static double tbias = 0.0;  /* weight on triple excess for non-constant triples */
static long long tex;        /* sum over non-constant triples of max(0, cnt-1) */
static char *isconst;        /* per value code: 1 if a=b=c */
static int mutcol[MAXK];
static int frozenrows = 0;
static int tabuL = 0;                 /* >0: Nurmela-style tabu instead of Metropolis */
static long long lastchg[MAXN][MAXK];  /* move index of last change of cell */

static uint64_t rs = 88172645463325252ULL;
static inline uint64_t rnd(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static inline double urand(void) { return (rnd() >> 11) * (1.0 / 9007199254740992.0); }

static inline void uadd(int id) { upos[id] = ulen; ulist[ulen++] = id; }
static inline void udel(int id) { int p = upos[id]; int l = ulist[--ulen]; ulist[p] = l; upos[l] = p; upos[id] = -1; }

static inline void pinc(int i, int j, int a, int b, int d) {
  int *p = &pc[pairidx[i][j] * V * V + a * V + b];
  if (a != b) {
    int old = *p, nw = old + d;
    int eo = old > V ? old - V : 0, en = nw > V ? nw - V : 0;
    diffex += en - eo;
  }
  *p += d;
}

/* set cell (r,c) to y, updating counters */
static void setcell(int r, int c, int y) {
  int x = A[r][c];
  if (x == y) return;
  for (int i = 0; i < K; i++) {
    if (i == c) continue;
    if (i < c) pinc(i, c, A[r][i], x, -1), pinc(i, c, A[r][i], y, +1);
    else pinc(c, i, x, A[r][i], -1), pinc(c, i, y, A[r][i], +1);
  }
  for (int i = 0; i < K; i++) {
    if (i == c) continue;
    for (int j = i + 1; j < K; j++) {
      if (j == c) continue;
      int a[3], cols[3], n = 0, vx = 0, vy = 0;
      cols[0] = i; cols[1] = j; cols[2] = c;
      /* sort cols */
      int s0 = i, s1 = j, s2 = c;
      if (s2 < s1) { int t = s1; s1 = s2; s2 = t; }
      if (s1 < s0) { int t = s0; s0 = s1; s1 = t; }
      if (s2 < s1) { int t = s1; s1 = s2; s2 = t; }
      (void)a; (void)cols; (void)n;
      int t = tri[s0][s1][s2];
      int v0 = (s0 == c) ? -1 : A[r][s0], v1 = (s1 == c) ? -1 : A[r][s1], v2 = (s2 == c) ? -1 : A[r][s2];
      vx = ((v0 < 0 ? x : v0) * V + (v1 < 0 ? x : v1)) * V + (v2 < 0 ? x : v2);
      vy = ((v0 < 0 ? y : v0) * V + (v1 < 0 ? y : v1)) * V + (v2 < 0 ? y : v2);
      int *px = &cnt[t * V3 + vx];
      if (!isconst[vx] && *px > 1) tex--;
      if (--(*px) == 0) uadd(t * V3 + vx);
      int *py = &cnt[t * V3 + vy];
      if (!isconst[vy] && *py >= 1) tex++;
      if ((*py)++ == 0) udel(t * V3 + vy);
    }
  }
  A[r][c] = y;
}

static void rebuild(void) {
  memset(cnt, 0, sizeof(int) * ntri * V3);
  memset(pc, 0, sizeof(int) * npair * V * V);
  diffex = 0;
  for (int r = 0; r < N; r++) {
    for (int i = 0; i < K; i++) for (int j = i + 1; j < K; j++) {
      pc[pairidx[i][j] * V * V + A[r][i] * V + A[r][j]]++;
      for (int l = j + 1; l < K; l++)
        cnt[tri[i][j][l] * V3 + (A[r][i] * V + A[r][j]) * V + A[r][l]]++;
    }
  }
  for (int p = 0; p < npair; p++) for (int a = 0; a < V; a++) for (int b = 0; b < V; b++)
    if (a != b && pc[p * V * V + a * V + b] > V) diffex += pc[p * V * V + a * V + b] - V;
  ulen = 0; tex = 0;
  for (int id = 0; id < ntri * V3; id++) {
    upos[id] = -1; if (cnt[id] == 0) uadd(id);
    if (!isconst[id % V3] && cnt[id] > 1) tex += cnt[id] - 1;
  }
}

static int tcols[MAXN][3];

/* exact cost delta of setting row r on columns c[0..2] to v[0..2], without applying */
static double delta3(int r, const int *c, const int *v) {
  uint8_t nr[MAXK]; memcpy(nr, A[r], K);
  int ch[MAXK] = {0};
  for (int z = 0; z < 3; z++) { if (nr[c[z]] != v[z]) ch[c[z]] = 1; nr[c[z]] = v[z]; }
  long du = 0, dt = 0, dd = 0;
  for (int t = 0; t < ntri; t++) {
    int i = tcols[t][0], j = tcols[t][1], l = tcols[t][2];
    if (!(ch[i] | ch[j] | ch[l])) continue;
    int o = (A[r][i] * V + A[r][j]) * V + A[r][l], n = (nr[i] * V + nr[j]) * V + nr[l];
    int co = cnt[t * V3 + o], cn = cnt[t * V3 + n];
    if (co == 1) du++;
    if (cn == 0) du--;
    if (!isconst[o] && co > 1) dt--;
    if (!isconst[n] && cn >= 1) dt++;
  }
  if (bias != 0) {
    for (int i = 0; i < K; i++) for (int j = i + 1; j < K; j++) {
      if (!(ch[i] | ch[j])) continue;
      int a = A[r][i], b = A[r][j], a2 = nr[i], b2 = nr[j];
      int *P = &pc[pairidx[i][j] * V * V];
      if (a != b && P[a * V + b] > V) dd--;
      if (a2 != b2 && P[a2 * V + b2] >= V) dd++;
    }
  }
  return du + bias * dd + tbias * dt;
}

static inline double cost(void) { return ulen + bias * diffex + tbias * tex; }

static void decode(int id, int *c, int *v) {
  int t = id / V3, val = id % V3;
  v[0] = val / (V * V); v[1] = (val / V) % V; v[2] = val % V;
  c[0] = tcols[t][0]; c[1] = tcols[t][1]; c[2] = tcols[t][2];
}

static void writearr(const char *fn) {
  FILE *f = fopen(fn, "w");
  if (!f) { perror(fn); return; }
  for (int r = 0; r < N; r++) {
    for (int c = 0; c < K; c++) fprintf(f, c ? " %d" : "%d", A[r][c]);
    fputc('\n', f);
  }
  fclose(f);
}

static int uniq_of_row(int r) {
  int u = 0;
  for (int i = 0; i < K; i++) for (int j = i + 1; j < K; j++) for (int l = j + 1; l < K; l++)
    if (cnt[tri[i][j][l] * V3 + (A[r][i] * V + A[r][j]) * V + A[r][l]] == 1) u++;
  return u;
}

static void delrow(int r) {
  /* remove row r: decrement counters by moving last row into r */
  for (int i = 0; i < K; i++) for (int j = i + 1; j < K; j++) {
    pinc(i, j, A[r][i], A[r][j], -1);
    for (int l = j + 1; l < K; l++) {
      int id = tri[i][j][l] * V3 + (A[r][i] * V + A[r][j]) * V + A[r][l];
      if (!isconst[id % V3] && cnt[id] > 1) tex--;
      if (--cnt[id] == 0) uadd(id);
    }
  }
  memcpy(A[r], A[N - 1], K);
  N--;
}

int main(int argc, char **argv) {
  const char *in = NULL, *out = "out";
  int target = 0, S = 24, descend = 0, minN = 0;
  double tlim = 60, T0 = 0.6, Tmin = 0.02, alpha = 0.999995;
  unsigned long long seed = 1;
  char mutspec[256] = "";
  K = 9; V = 7;
  for (int i = 1; i < argc; i++) {
    if (!strcmp(argv[i], "--in")) in = argv[++i];
    else if (!strcmp(argv[i], "--out")) out = argv[++i];
    else if (!strcmp(argv[i], "--n")) target = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--k")) K = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--v")) V = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--seed")) seed = strtoull(argv[++i], 0, 10);
    else if (!strcmp(argv[i], "--time")) tlim = atof(argv[++i]);
    else if (!strcmp(argv[i], "--sample")) S = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--T0")) T0 = atof(argv[++i]);
    else if (!strcmp(argv[i], "--Tmin")) Tmin = atof(argv[++i]);
    else if (!strcmp(argv[i], "--alpha")) alpha = atof(argv[++i]);
    else if (!strcmp(argv[i], "--freeze-rows")) frozenrows = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--mut-cols")) strncpy(mutspec, argv[++i], 255);
    else if (!strcmp(argv[i], "--descend")) descend = 1;
    else if (!strcmp(argv[i], "--min-n")) minN = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--bias")) bias = atof(argv[++i]);
    else if (!strcmp(argv[i], "--tabu")) tabuL = atoi(argv[++i]);
    else if (!strcmp(argv[i], "--tbias")) tbias = atof(argv[++i]);
    else { fprintf(stderr, "unknown arg %s\n", argv[i]); return 2; }
  }
  rs ^= seed * 0x9E3779B97F4A7C15ULL; for (int i = 0; i < 20; i++) rnd();
  V3 = V * V * V;
  isconst = calloc(V3, 1);
  for (int a = 0; a < V; a++) isconst[(a * V + a) * V + a] = 1;
  for (int c = 0; c < K; c++) mutcol[c] = mutspec[0] ? 0 : 1;
  if (mutspec[0]) { char *s = mutspec, *tok; while ((tok = strtok(s, ","))) { mutcol[atoi(tok)] = 1; s = NULL; } }
  ntri = 0;
  for (int i = 0; i < K; i++) for (int j = i + 1; j < K; j++) for (int l = j + 1; l < K; l++) {
    tri[i][j][l] = ntri; tcols[ntri][0] = i; tcols[ntri][1] = j; tcols[ntri][2] = l; ntri++;
  }
  npair = 0;
  for (int i = 0; i < K; i++) for (int j = i + 1; j < K; j++) pairidx[i][j] = npair++;
  cnt = malloc(sizeof(int) * ntri * V3); upos = malloc(sizeof(int) * ntri * V3);
  ulist = malloc(sizeof(int) * ntri * V3); pc = malloc(sizeof(int) * npair * V * V);
  N = 0;
  if (in) {
    FILE *f = fopen(in, "r"); if (!f) { perror(in); return 1; }
    int x, c = 0;
    while (fscanf(f, "%d", &x) == 1) { A[N][c++] = x; if (c == K) { c = 0; N++; } }
    fclose(f);
  }
  if (!target) target = N;
  while (N < target) { for (int c = 0; c < K; c++) A[N][c] = rnd() % V; N++; }
  N = target;
  rebuild();
  fprintf(stderr, "start N=%d k=%d v=%d unc=%d diffex=%lld frozenrows=%d\n", N, K, V, ulen, diffex, frozenrows);
  clock_t t0 = clock();
  double T = T0, cur = cost(), best = cur;
  static uint8_t B[MAXN][MAXK]; int bestN = N;
  memcpy(B, A, sizeof(uint8_t) * MAXK * N);
  long long moves = 0, lastimp = 0; double lastck = 0;
  int cand[MAXN];
  char fn[512];
  for (;;) {
    if (ulen == 0 && (bias == 0 || diffex == 0 || 1)) {
      if (ulen == 0) {
        snprintf(fn, sizeof fn, "%s_N%d.txt", out, N); writearr(fn);
        double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
        printf("FOUND N=%d diffex=%lld tex=%lld t=%.1f moves=%lld\n", N, diffex, tex, el, moves); fflush(stdout);
        if (!descend || N <= minN || N <= frozenrows + 1) break;
        int br = -1, bu = 1 << 30;
        for (int r = frozenrows; r < N; r++) { int u = uniq_of_row(r); if (u < bu || (u == bu && (rnd() & 1))) { bu = u; br = r; } }
        delrow(br);
        cur = cost(); best = cur; memcpy(B, A, sizeof(uint8_t) * MAXK * N); bestN = N; T = T0 * 0.5;
        fprintf(stderr, "deleted row, N=%d unc=%d\n", N, ulen);
      }
    }
    if ((moves & 1023) == 0) {
      double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
      if (el > tlim) break;
      if (el - lastck > 60) {
        lastck = el; snprintf(fn, sizeof fn, "%s.ckpt", out);
        uint8_t tmp[MAXN][MAXK]; int tn = N; memcpy(tmp, A, sizeof(uint8_t) * MAXK * N);
        memcpy(A, B, sizeof(uint8_t) * MAXK * bestN); N = bestN; writearr(fn); memcpy(A, tmp, sizeof(uint8_t) * MAXK * tn); N = tn;
        fprintf(stderr, "t=%.0f N=%d unc=%d best=%.1f T=%.3f moves=%lld (%.0f/s) diffex=%lld\n", el, N, ulen, best, T, moves, moves / el, diffex);
      }
    }
    moves++;
    int id = ulist[rnd() % ulen];
    int c[3], v[3]; decode(id, c, v);
    int nc = 0;
    for (int r = frozenrows; r < N; r++) {
      int ok = 1;
      for (int z = 0; z < 3; z++) if (!mutcol[c[z]] && A[r][c[z]] != v[z]) { ok = 0; break; }
      if (ok) cand[nc++] = r;
    }
    if (!nc) continue;
    int ns = nc < S ? nc : S;
    double bd = 1e18; int brow = -1;
    for (int s = 0; s < ns; s++) {
      int pick = s + rnd() % (nc - s); int r = cand[pick]; cand[pick] = cand[s]; cand[s] = r;
      if (tabuL) {
        int tb = 0;
        for (int z = 0; z < 3; z++) if (A[r][c[z]] != v[z] && lastchg[r][c[z]] > moves - tabuL && moves > tabuL) tb = 1;
        if (tb) continue;
      }
      double d = delta3(r, c, v);
      if (d < bd || (d == bd && (rnd() & 1))) { bd = d; brow = r; }
    }
    if (brow >= 0 && (tabuL || bd <= 0 || urand() < exp(-bd / T))) {
      for (int z = 0; z < 3; z++) { if (A[brow][c[z]] != v[z]) lastchg[brow][c[z]] = moves; setcell(brow, c[z], v[z]); }
      cur = cost();
      if (cur < best) { best = cur; memcpy(B, A, sizeof(uint8_t) * MAXK * N); bestN = N; lastimp = moves; }
    }
    T *= alpha; if (T < Tmin) T = Tmin;
    if (!tabuL && moves - lastimp > 3000000) { T = T0; lastimp = moves; }
  }
  double el = (double)(clock() - t0) / CLOCKS_PER_SEC;
  memcpy(A, B, sizeof(uint8_t) * MAXK * bestN); N = bestN; rebuild();
  snprintf(fn, sizeof fn, "%s_best.txt", out); writearr(fn);
  printf("END N=%d unc=%d diffex=%lld tex=%lld moves=%lld t=%.1f rate=%.0f/s\n", N, ulen, diffex, tex, moves, el, moves / el);
  return 0;
}
