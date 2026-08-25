from collections import deque
from binary_tree import BinaryTree

def bfs(bt):
    if not bt.root:
        return []

    result = []
    queue = deque([bt.root])

    while queue:
        node = queue.popleft()
        result.append(node.key)

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

    return result

bt = BinaryTree()
numbers = [50, 30, 70, 60, 40, 80, 20]
for num in numbers:
    bt.insert(num)
        
print(bfs(bt))