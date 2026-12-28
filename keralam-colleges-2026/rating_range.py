"""How far each overall rating moves when the weights change.

The overall rating is a weighted average, so it depends on the weights chosen.
This script moves every weight at random between half and double its present value,
5,000 times, and works out the overall rating each time in the same way.
The range holds the middle 90% of those results. It covers only the choice of weights.
It does not cover missing data or errors in the data.

Needs Python 3 and nothing else. Run it in this folder:  python3 rating_range.py
It reads csv/02-ratings-by-area.csv and csv/03-rating-method.csv and checks the published figures.
"""
import csv, os, random

SETS, SEED = 5000, 2026


def weight_sets(weights):
    """weights: {area: weight}, in the order of 03-rating-method.csv."""
    g = random.Random(SEED)
    return [{a: w * 2 ** g.uniform(-1, 1) for a, w in weights.items()} for _ in range(SETS)]


def overall(levels, weights, deduction):
    t = sum(weights[a] for a in levels)
    return round(max(1, sum(levels[a] * weights[a] for a in levels) / t - deduction) + 1e-9, 1)


def rating_range(levels, sets, deduction):
    v = sorted(overall(levels, w, deduction) for w in sets)
    return v[SETS // 20], v[SETS - SETS // 20 - 1]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    read = lambda n: list(csv.DictReader(open(os.path.join(here, 'csv', n), encoding='utf-8-sig')))
    weights = {r['Area']: float(r['Weight %']) for r in read('03-rating-method.csv')}
    sets, n, wrong = weight_sets(weights), 0, 0
    for r in read('02-ratings-by-area.csv'):
        if not r['Overall rating']:
            continue
        levels = {a: float(r[a + ' (1 to 5)']) for a in weights if r[a + ' (1 to 5)']}
        d = float(r['Deduction for retractions'] or 0)
        got = (overall(levels, weights, d), *rating_range(levels, sets, d))
        want = tuple(float(r[c]) for c in ('Overall rating', 'Range with other weights: low', 'Range with other weights: high'))
        n += 1
        if got != want:
            wrong += 1
            print('Differs:', r['Institution'], got, want)
    print(f'{n} overall ratings checked, {wrong} differ')


if __name__ == '__main__':
    main()
