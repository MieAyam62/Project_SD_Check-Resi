# Class Node
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

# getHeight
def getHeight(node):
    if not node:
        return 0
    return node.height

# getBalance
def getBalance(node):
    if not node:
        return 0
    return getHeight(node.left) - getHeight(node.right)

# rightRotate
def rightRotate(y):
    x = y.left
    T2 = x.right

    x.right = y
    y.left = T2

    y.height = 1 + max(getHeight(y.left), getHeight(y.right))
    x.height = 1 + max(getHeight(x.left), getHeight(x.right))
    return x

# leftRotate
def leftRotate(x):
    y = x.right
    T2 = y.left

    y.left = x
    x.right = T2

    y.height = 1 + max(getHeight(y.left), getHeight(y.right))
    x.height = 1 + max(getHeight(x.left), getHeight(x.right))
    return y

# Insert
def insert(node, key):
    if not Node:
        return Node(key)

    # Comparison
    if key <= node.key:
        node.left = insert(node.left, key)
    else:
        node.right = insert(node.right, key)

    # Update Height
    node.height = 1 + max(getHeight(node.left), getHeight(node.right))
    balance = getBalance(node)

    # Comparison
    # Left left
    if balance > 1 and key <= node.left.key:
        return rightRotate(node)
    # Right right
    elif balance < -1 and key > node.right.key:
        return leftRotate(node)
    # Left right
    elif balance > 1 and key > node.left.key:
        node.left = leftRotate(node.left)
        return rightRotate(node)
    # Right left
    elif balance <-1 and key <= node.right.key:
        node.right = rightRotate(node.right)
        return leftRotate(node)

    return node

# InOrder Traversal
def inOrderTraversal(node):
    if not node:
        return
    inOrderTraversal(node.left)
    print(node.key, end=" ")
    inOrderTraversal(node.right)

# Search
def search(node, key):
    if not node or key == node.key:
        return node

    if key < node.key:
        return search(node.left, key)
    return search(node.right, key)

# Cari resi paling lama
def getMinValueNode(node):
    current = node

    # Traversal left
    while current.left:
        current = current.left

    return current

# Delete
def deleteNode(node, key):
    # Guard
    if not node:
        return node

    # Traversal
    if key < node.key:
        node.left = deleteNode(node.left, key)
    elif key > node.key:
        node.right = deleteNode(node.right, key)
    # Ketemu
    else:
        # Kasus 1 anak atau 0 anak
        if node.left is None:
            return node.right
        elif node.right is None:
            return node.left

        # Kasus 2 anak, ambil nilai terkecil dari sebelah kanan
        temp = getMinValueNode(node.right)
        node.key = temp.key
        node.right = deleteNode(node.right, temp.key)

    # Kalau tree jadi kosong setelah dihapus
    if not node:
        return node

    # Update height node saat ini
    node.height = 1 + max(getHeight(node.left), getHeight(node.right))

    # Balance
    balance = getBalance(node)

    # Cek Balance
    # Comparison
    # Left left
    if balance > 1 and getBalance(node.left) >= 0:
        return rightRotate(node)
    # Right right
    elif balance < -1 and getBalance(node.right) < 0:
        return leftRotate(node)
    # Left right
    elif balance > 1 and getBalance(node.left) <= 0:
        node.left = leftRotate(node.left)
        return rightRotate(node)
    # Right left
    elif balance < -1 and getBalance(node.right) > 0:
        node.right = rightRotate(node.right)
        return leftRotate(node)

    return node

# Update
def update(root, old_key, new_key):
    if search(root, old_key) is None:
        print(f"Resi {old_key} tidak ada")
        return root

    root = deleteNode(root, old_key)
    root = insert(root, new_key)
    return root