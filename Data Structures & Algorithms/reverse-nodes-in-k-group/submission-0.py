# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head):
        if not head: return
        dummy = ListNode(0)
        dummy.next = head
        prev = None
        curr = head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        count = 0
        dummy = ListNode(0)
        dummy.next = curr = group_start = head
        prev_group_end = dummy
        while curr:
            count += 1
            if (count % k) == 0:
                continuation = curr.next
                curr.next = None
                new_head = self.reverseList(group_start)
                prev_group_end.next = new_head
                group_start.next = continuation
                
                prev_group_end = group_start
                group_start = continuation
                curr = continuation
            else: curr = curr.next
        return dummy.next