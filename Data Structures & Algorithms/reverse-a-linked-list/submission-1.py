# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        current = head
        
        while(current):
            print(f"Previo atual: {prev and prev.val}")
            aux = current.next

            current.next = prev
      

            prev = current
            current = aux

        


        return prev
