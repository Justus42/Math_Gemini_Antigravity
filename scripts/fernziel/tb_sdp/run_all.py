#!/usr/bin/env python3
"""TB-SDP: alle Laeufe des Berichts. Schreibt JSONL (eine Zeile je Lauf).

  python3 run_all.py docs/fernziel/tb_sdp/laeufe.jsonl
Jeder Lauf als eigener Prozess mit Zeitlimit 1800 s.
"""
import json
import subprocess
import sys
import time
from math import ceil

HERE = __import__('os').path.dirname(__file__) or '.'
SOLVE = f"{HERE}/tb_sdp_solve.py"


def run(args, out):
    t0 = time.time()
    try:
        p = subprocess.run([sys.executable, SOLVE] + args, capture_output=True, text=True, timeout=1800)
        line = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ''
        r = json.loads(line) if line.startswith('{') else {'args': args, 'status': 'solver_error'}
    except subprocess.TimeoutExpired:
        r = {'args': args, 'status': 'timeout'}
    r['args'] = args
    r['wall_s'] = round(time.time() - t0, 2)
    out.write(json.dumps(r) + '\n'); out.flush()
    b = r.get('bound')
    print(' '.join(args), r.get('status'), '' if b is None else f"{b:.3f} -> {ceil(b - 1e-6)}", flush=True)
    return r


def main():
    path = sys.argv[1]
    cells = [(2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (3, 3), (4, 3), (4, 4), (5, 5)]
    with open(path, 'w') as out:
        for t, q in cells:
            for obj in ('lin', 'sq'):
                run(['--t', str(t), '--q', str(q), '--level', 'lp', '--obj', obj], out)
            for obj in ('lin', 'sq', 'cube'):
                run(['--t', str(t), '--q', str(q), '--level', 'sdp', '--obj', obj], out)
        for t, q in ((4, 4), (5, 5)):
            run(['--t', str(t), '--q', str(q), '--level', 'lp', '--obj', 'sq', '--no-hull'], out)
            for flags in (['--no-hull'], ['--no-face-psd'], ['--no-hull', '--no-face-psd']):
                run(['--t', str(t), '--q', str(q), '--level', 'sdp', '--obj', 'cube'] + flags, out)
            run(['--t', str(t), '--q', str(q), '--level', 'sdp', '--obj', 'cube', '--solver', 'SCS'], out)
        for N in range(272, 281):
            run(['--t', '4', '--q', '4', '--level', 'sdp', '--fixN', str(N)], out)
        for N in range(3278, 3296):
            run(['--t', '5', '--q', '5', '--level', 'sdp', '--fixN', str(N)], out)


if __name__ == '__main__':
    main()
