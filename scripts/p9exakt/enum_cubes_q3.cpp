// Erschoepfende Aufzaehlung aller G-Bahnen gueltiger Multiplizitaetswuerfel m: F_3^3 -> Z_{>=1}
// fuer q = 3, M_3(full-bg3), M in {39, 40, 41, 42}.
//
// Kompilieren: g++ -O3 -std=c++17 -o /tmp/enum_cubes_q3 scripts/p9exakt/enum_cubes_q3.cpp
// Aufruf:      /tmp/enum_cubes_q3 M [AUSGABE_DATEI]
//
// Gueltigkeit (siehe docs/phase9/M3_EXAKT_KLEIN.md):
//   1. Jede der 27 Ebenen E_{al,be,h} = {c0 + al*c1 + be*c2 = h} hat Summe >= 13
//      (Ebenenschnitt + check_m23_q3.py) und liegt bei Summe == 13 in einer der 9
//      2D-3-Spalten-SAT-Bahnen SAT_13 (die uebrigen 5 sind DRAT-verifiziert UNSAT).
//   2. Daraus folgt fuer jede x-Gerade (y, z) die Doppelzaehl-Identitaet:
//        L(y, z) - 3 * min_x m(x, y, z) <= M - 39.
//   3. Mod G = F_3^3 rtimes B_3(F_3) (Ordnung 5832):
//      - Hat mindestens eine der 27 Ebenen Summe 13, bringt G diese Ebene auf c0 = 0
//        mit kanonischem 2D-Profil w0 in SAT_13 und 13 <= sum(c0=1) <= sum(c0=2).
//      - Fuer M = 42 zusaetzlich Fall (b): alle 27 Ebenen haben Summe genau 14 =>
//        alle 9 x-Geraden sind konstant m(0,y,z) = m(1,y,z) = m(2,y,z) mit sum w = 14.

#include <algorithm>
#include <array>
#include <fstream>
#include <functional>
#include <iostream>
#include <set>
#include <string>
#include <utility>
#include <vector>

using namespace std;

static inline int pidx(int x, int y, int z) { return x * 9 + y * 3 + z; }

int main(int argc, char** argv) {
    if (argc < 2) {
        cerr << "Usage: " << argv[0] << " M [out_file]\n";
        return 1;
    }
    int M = stoi(argv[1]);
    if (M < 39 || M > 42) {
        cerr << "M must be in {39, 40, 41, 42}\n";
        return 1;
    }
    string out_path = (argc >= 3) ? argv[2] : "";

    // 2D-Symmetriegruppe (Ordnung 108)
    vector<array<int, 9>> syms2;
    for (int a : {1, 2})
        for (int b = 0; b < 3; b++)
            for (int c = 0; c < 3; c++)
                for (int d : {1, 2})
                    for (int e = 0; e < 3; e++) {
                        array<int, 9> p;
                        for (int y = 0; y < 3; y++)
                            for (int z = 0; z < 3; z++)
                                p[y * 3 + z] = ((a * y + b * z + c) % 3) * 3 + ((d * z + e) % 3);
                        syms2.push_back(p);
                    }
    auto canon2 = [&](const array<int, 9>& w) {
        array<int, 9> best = w;
        for (const auto& p : syms2) {
            array<int, 9> cur;
            for (int i = 0; i < 9; i++) cur[i] = w[p[i]];
            if (cur < best) best = cur;
        }
        return best;
    };

    const set<array<int, 9>> sat13 = {
        {1, 1, 1, 1, 1, 1, 1, 3, 3}, {1, 1, 1, 1, 1, 2, 1, 2, 3}, {1, 1, 1, 1, 1, 2, 1, 3, 2},
        {1, 1, 1, 1, 1, 2, 2, 2, 2}, {1, 1, 1, 1, 1, 3, 1, 1, 3}, {1, 1, 1, 1, 2, 2, 1, 2, 2},
        {1, 1, 1, 1, 2, 2, 2, 1, 2}, {1, 1, 2, 1, 1, 2, 1, 1, 3}, {1, 1, 2, 1, 1, 2, 1, 2, 2}};

    // 27 Ebenen E_{al, be, h}, indiziert durch (y, z)
    vector<array<int, 9>> planes;
    for (int al = 0; al < 3; al++)
        for (int be = 0; be < 3; be++)
            for (int h = 0; h < 3; h++) {
                array<int, 9> pl;
                for (int y = 0; y < 3; y++)
                    for (int z = 0; z < 3; z++) {
                        int x = (h - al * y - be * z + 90) % 3;
                        pl[y * 3 + z] = pidx(x, y, z);
                    }
                planes.push_back(pl);
            }

    // 3D-Symmetriegruppe G = F_3^3 rtimes B_3(F_3) (Ordnung 5832)
    vector<array<int, 27>> syms3;
    syms3.reserve(5832);
    for (int l0 : {1, 2})
        for (int l1 : {1, 2})
            for (int l2 : {1, 2})
                for (int u01 = 0; u01 < 3; u01++)
                    for (int u02 = 0; u02 < 3; u02++)
                        for (int u12 = 0; u12 < 3; u12++)
                            for (int t0 = 0; t0 < 3; t0++)
                                for (int t1 = 0; t1 < 3; t1++)
                                    for (int t2 = 0; t2 < 3; t2++) {
                                        array<int, 27> p;
                                        for (int x = 0; x < 3; x++)
                                            for (int y = 0; y < 3; y++)
                                                for (int z = 0; z < 3; z++)
                                                    p[pidx(x, y, z)] = pidx(
                                                        (l0 * x + u01 * y + u02 * z + t0) % 3,
                                                        (l1 * y + u12 * z + t1) % 3,
                                                        (l2 * z + t2) % 3);
                                        syms3.push_back(p);
                                    }

    auto canon3 = [&](const array<int, 27>& c) {
        array<int, 27> best = c;
        for (const auto& p : syms3) {
            array<int, 27> cur;
            for (int i = 0; i < 27; i++) cur[i] = c[p[i]];
            if (cur < best) best = cur;
        }
        return best;
    };

    int ms = M - 39;
    set<array<int, 27>> orbs;
    long long raw = 0;
    vector<pair<int, int>> pairs;
    for (int s1 = 13; s1 * 2 <= M - 13; s1++) pairs.push_back({s1, M - 13 - s1});

    // Teil A: mindestens eine 13er-Ebene -> o. B. d. A. c0 = 0 in sat13
    for (const auto& w0 : sat13) {
        vector<vector<pair<int, int>>> opts(9);
        int mn1[10] = {}, mx1[10] = {}, mn2[10] = {}, mx2[10] = {};
        for (int i = 0; i < 9; i++) {
            int m0 = w0[i];
            for (int m1 = max(1, m0 - ms); m1 <= m0 + ms; m1++)
                for (int m2 = max(1, m0 - ms); m2 <= m0 + ms; m2++)
                    if (m0 + m1 + m2 - 3 * min({m0, m1, m2}) <= ms) opts[i].push_back({m1, m2});
        }
        for (int i = 8; i >= 0; i--) {
            int a1 = 99, b1 = 0, a2 = 99, b2 = 0;
            for (auto [m1, m2] : opts[i]) {
                a1 = min(a1, m1);
                b1 = max(b1, m1);
                a2 = min(a2, m2);
                b2 = max(b2, m2);
            }
            mn1[i] = mn1[i + 1] + a1;
            mx1[i] = mx1[i + 1] + b1;
            mn2[i] = mn2[i + 1] + a2;
            mx2[i] = mx2[i + 1] + b2;
        }
        array<int, 27> cube;
        for (int i = 0; i < 9; i++) cube[i] = w0[i];
        for (auto [s1, s2] : pairs) {
            function<void(int, int, int)> dfs = [&](int i, int c1, int c2) {
                if (c1 + mn1[i] > s1 || c1 + mx1[i] < s1 || c2 + mn2[i] > s2 || c2 + mx2[i] < s2) return;
                if (i == 9) {
                    for (const auto& pl : planes) {
                        int s = 0;
                        for (int k = 0; k < 9; k++) s += cube[pl[k]];
                        if (s < 13) return;
                    }
                    for (const auto& pl : planes) {
                        array<int, 9> sl;
                        int s = 0;
                        for (int k = 0; k < 9; k++) {
                            sl[k] = cube[pl[k]];
                            s += sl[k];
                        }
                        if (s == 13 && !sat13.count(canon2(sl))) return;
                    }
                    raw++;
                    orbs.insert(canon3(cube));
                    return;
                }
                for (auto [m1, m2] : opts[i]) {
                    cube[9 + i] = m1;
                    cube[18 + i] = m2;
                    dfs(i + 1, c1 + m1, c2 + m2);
                }
            };
            dfs(0, 0, 0);
        }
    }

    // Teil B (nur M = 42): alle 27 Ebenen haben Summe genau 14 => m(0,y,z) = m(1,y,z) = m(2,y,z)
    if (M == 42) {
        array<int, 9> w14;
        function<void(int, int)> dfs14 = [&](int i, int rem) {
            if (i == 8) {
                w14[8] = rem;
                array<int, 27> cube;
                for (int x = 0; x < 3; x++)
                    for (int k = 0; k < 9; k++) cube[x * 9 + k] = w14[k];
                orbs.insert(canon3(cube));
                return;
            }
            for (int v = 1; v <= rem - (8 - i); v++) {
                w14[i] = v;
                dfs14(i + 1, rem - v);
            }
        };
        dfs14(0, 14);
    }

    int n_dbl = 0;
    for (const auto& c : orbs) {
        bool dbl = false;
        for (int z = 0; z < 3; z++) {
            bool all2 = true;
            for (int x = 0; x < 3; x++)
                for (int y = 0; y < 3; y++)
                    if (c[pidx(x, y, z)] < 2) all2 = false;
            if (all2) dbl = true;
        }
        if (dbl) n_dbl++;
    }
    cout << "M=" << M << ": raw=" << raw << " G-orbits=" << orbs.size()
         << " with_double_layer=" << n_dbl << " without=" << (orbs.size() - n_dbl) << "\n";

    if (!out_path.empty()) {
        ofstream fout(out_path);
        for (const auto& c : orbs) {
            for (int i = 0; i < 27; i++) fout << c[i] << (i == 26 ? '\n' : ' ');
        }
    }
    return 0;
}
