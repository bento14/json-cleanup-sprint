[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/bento14/json-cleanup-sprint/rank.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/bento14/json-cleanup-sprint/reward.svg)](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

# JSON Cleanup Sprint: One Program, Perfect Output

Entry for the [make.fun bounty](https://make.fun/c/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88):
`main.py` writes one short Node.js 22 program as the entry text.
That program reads a JSON array of objects from stdin, keeps the
first record for each `id`, sorts the survivors by ascending
numeric `id`, and writes exactly the resulting JSON array to
stdout, with every field preserved.

## How it works

One pass over the input indexes records in a `Map` keyed by `id`,
storing a record only the first time its `id` is seen, so later
duplicates carrying different data are dropped whole and stored
records are never modified. Only the survivors are sorted, with a
comparison comparator — `(a.id > b.id) - (a.id < b.id)` — rather
than subtraction, so ordering stays exact for negative ids and
ids at the safe-integer extremes. Standard library only, no
logging: stdout is exactly the JSON array.

## Verification

Locally (simulation, not the house grade): 12 checks pass — empty
array, single record, first-wins against a later duplicate with
extra fields, negatives, both safe-integer extremes, `-0` versus
`0`, nested/null/array/unicode fields preserved, reverse-sorted
input, all duplicates, numeric (not string) ordering of
2/9/10/100, whitespace-padded input, and a 200,000-record input
with half duplicates producing 100,000 strictly ascending
survivors. The entry text is well under the 1,000-character gate.
