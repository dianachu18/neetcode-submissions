# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        ptr = head
        visited = []

        if head:
            visited.append(ptr.val)
            ptr = ptr.next
            if ptr is None:
                return False
        else:
            return False

        while ptr:
            if ptr.next is None:
                return False
            if ptr.val in visited:
                return True
            else:
                visited.append(ptr.val)
                ptr = ptr.next
