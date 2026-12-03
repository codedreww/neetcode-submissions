# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        second_prev = None
        slow.next = None

        while second:
            nxt = second.next
            second.next = second_prev
            second_prev = second
            second = nxt

        first, second = head, second_prev

        while second:
            tmp1, tmp2 = first.next, second.next  
            first.next = second                  
            second.next = tmp1                    
            first, second = tmp1, tmp2      

