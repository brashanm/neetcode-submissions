# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        def interpret(node) -> int:
            multiple = 1
            count = 0
            while node:
                count += node.val * multiple
                multiple *= 10
                node = node.next

            return count
        
        l1_number = interpret(l1)
        l2_number = interpret(l2)
        sum_num = l1_number + l2_number

        array = []
        while True:
            new_node = ListNode(sum_num % 10, None)
            array.append(new_node)
            sum_num = sum_num // 10
            if sum_num == 0:
                break
        
        for i in range(len(array) - 1):
            array[i].next = array[i + 1]

        return array[0]