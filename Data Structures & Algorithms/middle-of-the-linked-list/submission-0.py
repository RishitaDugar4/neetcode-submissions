# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        '''
        find length
        mid = length/2
        make head that mid
        '''

        curr = head
        length = 0
        while curr:
            length += 1
            curr = curr.next

        mid = length // 2
        pos = 0
        while head and pos != mid:
            head = head.next  
            pos += 1

        return head      