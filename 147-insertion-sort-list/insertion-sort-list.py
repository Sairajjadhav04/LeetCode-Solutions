# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def insertionSortList(self, head):
        d = ListNode(0)
        curr = head 
        while curr :
            next_node = curr.next 
            prev = d 
            while prev.next and prev.next.val<curr.val:
                prev = prev.next
            curr.next = prev.next
            prev.next = curr
            curr = next_node
        return d.next
        
        