"""Random and skewed access patterns: splay depth against a plain sorted list."""
import random
import time

from splaytree import SplayTree

rng = random.Random(0)
tree = SplayTree()
for key in range(20000):
    tree[rng.randrange(1_000_000)] = key
print(f"20000 random inserts: {len(tree)} keys, tree depth {tree.depth()}")

present = [key for key, _ in tree.items()]
start = time.perf_counter()
for _ in range(50000):
    tree[rng.choice(present)]
lookup_seconds = time.perf_counter() - start
print(f"  50000 random lookups {lookup_seconds:.3f} s ({lookup_seconds / 50000 * 1e6:.1f} us each), depth now {tree.depth()}")

# a skewed pattern: 90 percent of accesses hit the same 10 keys
hot = list(tree.items())[:10]
hot_keys = [key for key, _ in hot]
start = time.perf_counter()
for _ in range(50000):
    if rng.random() < 0.9:
        tree[rng.choice(hot_keys)]
    else:
        tree[rng.choice(present)]
skewed_seconds = time.perf_counter() - start
print(f"  50000 skewed lookups {skewed_seconds:.3f} s ({skewed_seconds / 50000 * 1e6:.1f} us each)")

start = time.perf_counter()
for key in list(tree.items()):
    pass
sorted_keys = [key for key, _ in tree.items()]
print(f"  full in-order walk of {len(sorted_keys)} keys in {time.perf_counter() - start:.3f} s, sorted: {sorted_keys == sorted(sorted_keys)}")

print()
print("splaying makes the most recent key the root, so a repeated lookup is free")
key = sorted_keys[len(sorted_keys) // 2]
tree[key]
first_root = tree.root.key
start = time.perf_counter()
for _ in range(10000):
    tree[key]
repeat_seconds = time.perf_counter() - start
print(f"  10000 repeats of key {key}: {repeat_seconds:.3f} s, root stayed {tree.root.key == first_root}")
