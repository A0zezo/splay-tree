"""A splay tree: every access rotates the touched node to the root.

The tree keeps no balance information. Instead, each lookup, insert or delete splays the node it touched
to the root with a sequence of zig, zig-zig and zig-zag rotations. Recently used keys end up near the top,
which is why a splay tree beats a plain binary search tree on skewed access patterns and why a single worst
case lookup is O(n) even though the amortised cost over a sequence is O(log n).
"""
from __future__ import annotations


class _Node:
    __slots__ = ("key", "value", "left", "right", "parent")

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.parent = None


class SplayTree:
    def __init__(self):
        self.root = None
        self.size = 0

    def __len__(self) -> int:
        return self.size

    def __contains__(self, key) -> bool:
        node = self._find(key)
        return node is not None

    def __getitem__(self, key):
        node = self._find(key)
        if node is None:
            raise KeyError(key)
        return node.value

    def __setitem__(self, key, value):
        self.insert(key, value)

    def _rotate_left(self, node):
        parent = node.parent
        grandparent = parent.parent
        parent.right = node.left
        if node.left is not None:
            node.left.parent = parent
        node.left = parent
        parent.parent = node
        node.parent = grandparent
        if grandparent is not None:
            if grandparent.left is parent:
                grandparent.left = node
            else:
                grandparent.right = node

    def _rotate_right(self, node):
        parent = node.parent
        grandparent = parent.parent
        parent.left = node.right
        if node.right is not None:
            node.right.parent = parent
        node.right = parent
        parent.parent = node
        node.parent = grandparent
        if grandparent is not None:
            if grandparent.left is parent:
                grandparent.left = node
            else:
                grandparent.right = node

    def _splay(self, node):
        while node.parent is not None:
            parent = node.parent
            grandparent = parent.parent
            if grandparent is None:
                if parent.left is node:
                    self._rotate_right(node)
                else:
                    self._rotate_left(node)
            elif grandparent.left is parent and parent.left is node:
                self._rotate_right(parent)
                self._rotate_right(node)
            elif grandparent.right is parent and parent.right is node:
                self._rotate_left(parent)
                self._rotate_left(node)
            elif grandparent.left is parent and parent.right is node:
                self._rotate_left(node)
                self._rotate_right(node)
            else:
                self._rotate_right(node)
                self._rotate_left(node)
        self.root = node

    def _find(self, key):
        node = self.root
        last = None
        while node is not None:
            last = node
            if key == node.key:
                self._splay(node)
                return node
            node = node.left if key < node.key else node.right
        if last is not None:
            self._splay(last)
        return None

    def insert(self, key, value):
        if self.root is None:
            self.root = _Node(key, value)
            self.size = 1
            return
        node = self.root
        while True:
            if key == node.key:
                node.value = value
                self._splay(node)
                return
            if key < node.key:
                if node.left is None:
                    node.left = _Node(key, value)
                    node.left.parent = node
                    self.size += 1
                    self._splay(node.left)
                    return
                node = node.left
            else:
                if node.right is None:
                    node.right = _Node(key, value)
                    node.right.parent = node
                    self.size += 1
                    self._splay(node.right)
                    return
                node = node.right

    def delete(self, key):
        node = self._find(key)
        if node is None:
            raise KeyError(key)
        left, right = node.left, node.right
        if left is not None:
            left.parent = None
        if right is not None:
            right.parent = None
        self.size -= 1
        if left is None:
            self.root = right
            return
        self.root = left
        left.parent = None
        # splay the largest key of the left subtree to its root, then hang the right subtree there
        current = left
        while current.right is not None:
            current = current.right
        self._splay(current)
        current.right = right
        if right is not None:
            right.parent = current

    def minimum(self):
        if self.root is None:
            return None
        node = self.root
        while node.left is not None:
            node = node.left
        self._splay(node)
        return node.key, node.value

    def maximum(self):
        if self.root is None:
            return None
        node = self.root
        while node.right is not None:
            node = node.right
        self._splay(node)
        return node.key, node.value

    def items(self):
        stack = []
        node = self.root
        while stack or node is not None:
            while node is not None:
                stack.append(node)
                node = node.left
            node = stack.pop()
            yield node.key, node.value
            node = node.right

    def depth(self) -> int:
        """The height of the tree, for showing how far from balanced it can get."""
        if self.root is None:
            return 0
        best = 0
        stack = [(self.root, 1)]
        while stack:
            node, level = stack.pop()
            best = max(best, level)
            if node.left is not None:
                stack.append((node.left, level + 1))
            if node.right is not None:
                stack.append((node.right, level + 1))
        return best
