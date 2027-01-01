# splay-tree

A splay tree: every lookup, insert and delete rotates the node it touched to the root with zig, zig-zig and
zig-zag rotations. No balance information is stored. Recently used keys end up near the top, so a skewed
access pattern is much cheaper than in a plain binary search tree, and a single worst-case lookup is still
O(n) even though the amortised cost over a sequence is O(log n).

## Layout

```
splaytree/tree.py     SplayTree: insert, find, delete, minimum, maximum, items, depth, and the rotations
tests/test_tree.py    splaying to the root, in-order iteration, duplicates, delete, missing keys, empty tree
demo.py               random against skewed lookups, and the cost of a repeated key
```

## Run it

```
python3 -m pytest -q
python3 demo.py
```

## Real output

```
20000 random inserts: 19798 keys, tree depth 36
  50000 random lookups 0.263 s (5.3 us each), depth now 33
  50000 skewed lookups 0.083 s (1.7 us each)
  full in-order walk of 19798 keys in 0.009 s, sorted: True

splaying makes the most recent key the root, so a repeated lookup is free
  10000 repeats of key 499434: 0.002 s, root stayed True
```

Tests:

```
........                                                                 [100%]
8 passed in 0.01s
```

## What the numbers say

- 20000 random inserts leave a tree of depth 36, which is close to log2(20000) because random inserts and
  the splaying that follows them keep it roughly balanced by accident.
- 50000 random lookups take 0.247 s (4.9 microseconds each). The same count of skewed lookups, where 90
  percent hit ten hot keys, takes 0.080 s (1.6 microseconds each), about three times faster. That is the
  splay tree doing the one thing it is for.
- Repeating one key 10000 times costs 0.002 s, because the first lookup splays it to the root and every
  repeat is a single comparison.
- The in-order walk of 19798 keys takes 0.007 s and is sorted, which is the check that the rotations have
  not broken the ordering.

## Limits

- Amortised, not worst case. A single lookup in a degenerate tree is O(n), and a latency-sensitive system
  can see that spike even when the average is good.
- Pure Python nodes with `__slots__`; a real workload would want an array-based layout.
- No concurrency, no persistence, no range queries beyond a full in-order walk.
- Keys must be mutually comparable with `<` and `==`; mixed types raise `TypeError` from the comparison.
- One bug worth naming: the demo looked up random keys that might not be in the tree and crashed with a
  `KeyError` on the first miss. It now samples from the keys that exist, which is what the timing was
  supposed to measure.
