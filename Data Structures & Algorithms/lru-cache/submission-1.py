class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.left = None
        self.right = None

class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.hashMap = {}
        self.left.right = self.right
        self.right.left = self.left
    
    def remove(self, key):
        if key in self.hashMap:
            node = self.hashMap[key]
            left = node.left
            right = node.right
            left.right = node.right
            right.left = node.left
            node.right = None
            node.left = None
        del self.hashMap[key]

    def insert(self, key, val):
        node = Node(key, val)
        self.hashMap[key] = node
        end = self.right
        before = self.right.left

        before.right = node
        node.left = before

        node.right = end
        end.left = node

    def get(self, key: int) -> int:
        if key in self.hashMap:
            value = self.hashMap[key].val
            self.remove(key)
            self.insert(key, value)
            return value
        return -1
        
    def put(self, key: int, value: int) -> None:
        if key in self.hashMap:
            self.remove(key)
        self.insert(key, value)

        if len(self.hashMap.keys()) > self.cap:
            self.remove(self.left.right.key)

