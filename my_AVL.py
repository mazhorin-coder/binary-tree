from binary_tree import BinaryTree, Node

class AVLTree(BinaryTree):
    def get_height(self, node):
        if not node:
            return 0
        return node.height

    def _get_balance(self, node):
            if not node:
                return 0
            return self.get_height(node.left) - self.get_height(node.right)

    def right_rotate(self, y):
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        y.height = max(self.get_height(y.left), self.get_height(y.right)) + 1
        x.height = max(self.get_height(x.left), self.get_height(x.right)) + 1
        return x

    def left_rotate(self, x):
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        x.height = max(self.get_height(x.left), self.get_height(x.right)) + 1
        y.height = max(self.get_height(y.left), self.get_height(y.right)) + 1
        return y

    def rebalance(self, node, key):
        if not node:
            return node

        node.height = max(self.get_height(node.left), self.get_height(node.right)) + 1
        balance = self._get_balance(node)

        if balance > 1 and key < node.left.key:
            return self.right_rotate(node)
        if balance < -1 and key > node.right.key:
            return self.left_rotate(node)
        if balance > 1 and key > node.left.key:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        if balance < -1 and key < node.right.key:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    def _insert(self, root, key):
        if not root:
            return Node(key)
        if key < root.key:
            root.left - self._insert(root.left, key)
        else:
            root.right = self._insert(root.right, key)
        return self.rebalance(root, key)
    
avl = AVLTree()
avl.insert(10)
avl.insert(20)
avl.insert(30)

print(f"Корень дерева: {avl.root.key}")
print(f"Левое поддерево: {avl.root.left.key}")
print(f"Правое поддерево: {avl.root.right.key}")