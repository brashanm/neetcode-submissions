"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        current = head
        hashmap = {None: None}

        while current:
            new_node = Node(current.val, None, None)
            hashmap[current] = new_node
            current = current.next

        node = head
        while node:
            deep = hashmap[node]
            deep.next = hashmap[node.next]
            deep.random = hashmap[node.random]
            node = node.next
        
        return hashmap[head]



            




