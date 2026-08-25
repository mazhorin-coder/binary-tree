from binary_tree import BinaryTree

def preorder(node, result=None):
    if result is None: result = []
    if node:
        result.append(node.key)
        preorder(node.left, result)
        preorder(node.right, result)
    return result

def inorder(node, result=None):
    if result is None: result = []
    if node:
        inorder(node.left, result)
        result.append(node.key)
        inorder(node.right, result)
    return result

def postorder(node, result=None):
    if result is None: result = []
    if node:
        postorder(node.left, result)
        postorder(node.right, result)
        result.append(node.key)
    return result

bt = BinaryTree()
numbers = [50, 30, 70, 20, 40, 60, 80]
for num in numbers:
    bt.insert(num)

print("Прямой обход (preorder):", preorder(bt.root))
print("симметричный обход (inorder):", inorder(bt.root))
print("обратный обход (postorder):", postorder(bt.root))