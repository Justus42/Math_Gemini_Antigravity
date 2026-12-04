#!/usr/bin/env python3
"""Markdown-Tabellen fuer TB_SDP.md aus laeufe.jsonl."""
import json
import sys
from math import ceil

KNOWN = {(2, 2): '5', (3, 2): '10', (4, 2): '21', (5, 2): '42', (6, 2): '85', (7, 2): '170',
         (3, 3): '33 (exakt)', (4, 3): '≥ 99 (Lit.), ≤ 111 (Tab.)', (4, 4): 'B2 278, Tab. 340',
         (5, 5): 'B2 3295, Tab. 4250'}


def fmt(r):
    if 'bound' not in r:
        return r['status']
    b = r['bound']
    st = '' if r['status'] == 'optimal' else '*'
    return f"{b:.3f} → {ceil(b - 1e-6)}{st}"


def minres(r):
    rs = r.get('residuals')
    if not rs:
        return ''
    psd = min(v for k, v in rs.items() if k != 'lin') if any(k != 'lin' for k in rs) else None
    return (f"{psd:.1e}" if psd is not None else '–') + f" / {rs['lin']:.1e}"


def main():
    R = [json.loads(l) for l in open(sys.argv[1])]
    get = lambda pred: [r for r in R if pred(r)]
    print("| `(t, t+2, q)` | LP lin | LP sq | SDP lin | SDP sq | SDP cube | bekannt |")
    print("|---|---|---|---|---|---|---|")
    cells = []
    for r in R:
        c = (r.get('t'), r.get('q'))
        if c not in cells and c[0] is not None:
            cells.append(c)
    for t, q in cells:
        def one(level, obj):
            x = get(lambda r: r.get('t') == t and r.get('q') == q and r['args'] ==
                    ['--t', str(t), '--q', str(q), '--level', level, '--obj', obj])
            return fmt(x[0]) if x else ''
        print(f"| `({t},{t+2},{q})` | {one('lp','lin')} | {one('lp','sq')} | {one('sdp','lin')} | "
              f"{one('sdp','sq')} | {one('sdp','cube')} | {KNOWN.get((t, q), '')} |")
    print()
    print("| Zelle | Variante | Wert | Status | min. Residuum PSD / linear | Wandzeit s |")
    print("|---|---|---|---|---|---|")
    for r in R:
        a = r['args']
        if ('--no-hull' in a or '--no-face-psd' in a or 'SCS' in a) or \
           (a[-2:] == ['--obj', 'cube'] and r.get('q') in (4, 5) and r.get('t') == r.get('q')):
            var = ' '.join(x for x in a[6:] if x not in ('--obj',)) or 'voll'
            if a[5] == 'lp':
                var = 'LP ' + var
            print(f"| `({r.get('t')},{r.get('n')},{r.get('q')})` | {var} | {fmt(r)} | {r['status']} | "
                  f"{minres(r)} | {r['wall_s']} |")
    print()
    print("| Zelle | `N` | Status | min. Residuum PSD / linear | Wandzeit s |")
    print("|---|---|---|---|---|")
    for r in R:
        if '--fixN' in r['args']:
            t = r['args'][1]; q = r['args'][3]; N = r['args'][-1]
            print(f"| `({t},{int(t)+2},{q})` | {N} | {r['status']} | {minres(r)} | {r['wall_s']} |")
    print()
    print(f"Laeufe: {len(R)}; Summe Wandzeit: {sum(r['wall_s'] for r in R):.0f} s")


if __name__ == '__main__':
    main()
