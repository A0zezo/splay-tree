import random

import pytest

from splaytree import SplayTree


def test_insert_and_find_splay_to_the_root():
    tree = SplayTree()
    for key in (5, 3, 8, 1, 4):
        tree[key] = f"v{key}"
    assert len(tree) == 5
    assert tree[4] == "v4"
    assert tree.root.key == 4
    assert tree[1] == "v1"
    assert tree.root.key == 1


def test_items_are_in_order():
    rng = random.Random(0)
    keys = [rng.randrange(1000) for _ in range(200)]
    tree = SplayTree()
    for key in keys:
        tree[key] = key * 2
    assert [key for key, _ in tree.items()] == sorted(set(keys))


def test_duplicate_insert_updates_the_value():
    tree = SplayTree()
    tree[1] = "first"
    tree[1] = "second"
    assert tree[1] == "second"
    assert len(tree) == 1


def test_delete_keeps_the_rest():
    tree = SplayTree()
    for key in range(20):
        tree[key] = key
    tree.delete(7)
    assert 7 not in tree
    assert len(tree) == 19
    assert [key for key, _ in tree.items()] == [key for key in range(20) if key != 7]
    with pytest.raises(KeyError):
        tree.delete(7)


def test_minimum_and_maximum():
    tree = SplayTree()
    for key in (5, 2, 9):
        tree[key] = key
    assert tree.minimum() == (2, 2)
    assert tree.maximum() == (9, 9)
    assert SplayTree().minimum() is None


def test_sequential_insert_is_deep_but_still_works():
    tree = SplayTree()
    for key in range(200):
        tree[key] = key
    assert len(tree) == 200
    assert tree.depth() <= 200
    assert tree[0] == 0
    assert tree.root.key == 0


def test_missing_key_splays_the_last_node_seen():
    tree = SplayTree()
    for key in (10, 20, 30):
        tree[key] = key
    assert 25 not in tree
    assert tree.root.key in (20, 30)


def test_empty_tree():
    tree = SplayTree()
    assert len(tree) == 0
    assert list(tree.items()) == []
    assert tree.depth() == 0
    with pytest.raises(KeyError):
        tree[1]
