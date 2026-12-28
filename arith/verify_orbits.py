"""Check the new tangent-factor input for the arithmetic orbit count."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'rank' / 'period'))
from verify_sections import p, getU, compute, tangent

CASES = (
    ([7412, 12004, 11124, 47324, 22162, 96465, 87782, 40388, 32975],
     {'012': [3], '123': [4], '234': [7], '135': [1, 5]}),
    ([31190, 77678, 71333, 17094, 48490, 79157, 62135, 82014, 76133],
     {'136': [3]}),
)

def main():
    assert p == 100003
    for row, targets in CASES:
        print('Prime', p, 'test row', row, flush=True)
        assert len(set(row)) == 9
        W = getU(row)
        H = compute(W)
        for label, wanted in targets.items():
            x, y, t = tangent(H, W, label)
            assert t.degree() == sum(wanted)
            assert t.gcd(t.derivative()).degree() == 0
            degrees = sorted(f.degree() for f, exp in t.factor()[1] for _ in range(exp))
            assert degrees == wanted
            print(label, 'centre', (x, y), 'degrees', degrees, flush=True)
    # The last three spectra are previous mathematical inputs, not new modular tests.
    spectra = [v for _, targets in CASES for v in targets.values()] + [[1, 1], [2], [1, 1]]
    geometric = 12 + 2 * sum(map(sum, spectra))
    arithmetic = 12 + 2 * sum(map(len, spectra))
    rational = 12 + 2 * sum(v.count(1) for v in spectra)
    assert (geometric, arithmetic, rational) == (70, 34, 22)
    print('PASS. Geometric marks, closed points, rational marks:', geometric, arithmetic, rational)

if __name__ == '__main__':
    main()
