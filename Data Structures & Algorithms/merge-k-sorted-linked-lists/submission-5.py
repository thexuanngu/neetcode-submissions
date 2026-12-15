# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        while len(lists) > 1:
            mergedLists = []
            for i in range(0, len(lists), 2):
                list1 = lists[i]
                list2 = lists[i + 1] if i + 1 < len(lists) else None
                mergedLists.append(self.mergeLists(list1, list2))
            lists = mergedLists
        return lists[0] if lists else None

        
    def mergeLists(self, list1, list2):
        dummy = ListNode()
        curr = dummy

        while list1 or list2:
            if not list1:
                curr.next = list2
                list2 = list2.next
                break;

            elif not list2:
                curr.next = list1
                list1 = list1.next
                break

            else:
                if list1.val <= list2.val:
                    curr.next = list1
                    list1 = list1.next
                    curr = curr.next
                else:
                    curr.next = list2
                    list2 = list2.next
                    curr = curr.next
        return dummy.next
