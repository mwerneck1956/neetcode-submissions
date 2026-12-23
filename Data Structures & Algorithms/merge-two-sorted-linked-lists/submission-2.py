# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        currA = list1
        currB = list2

        newHead = ListNode(1)
        current = newHead

        while(currA and currB):
            if currA.val > currB.val:
                current.next = ListNode(currB.val)
                currB = currB.next
            else:
                current.next = ListNode(currA.val)
                currA = currA.next
            
            current = current.next

        if currA or currB:
            current.next = currA or currB    

        return newHead.next
        