class ListNode:
    def __init__(self, key = -1, val = -1, nextNode = None):
        self.key = key
        self.val = val
        self.nextNode = nextNode

class MyHashMap:

    def __init__(self):
        # key -> table index -> value
        self.hashMap = [ListNode() for _ in range(1000)]

    def hash(self, key):
        return key % len(self.hashMap)

    def put(self, key: int, value: int) -> None:
        cur = self.hashMap[self.hash(key)]
        while cur.nextNode:
            if cur.nextNode.key == key:
                cur.nextNode.val = value
                return
            cur = cur.nextNode
        cur.nextNode = ListNode(key, value)
        
    def get(self, key: int) -> int:
        cur = self.hashMap[self.hash(key)].nextNode

        while cur:
            if cur.key == key:
                return cur.val
            cur = cur.nextNode
        return -1

    def remove(self, key: int) -> None:
        cur = self.hashMap[self.hash(key)]

        while cur.nextNode:
            if cur.nextNode.key == key:
                cur.nextNode = cur.nextNode.nextNode
                return 
            cur = cur.nextNode
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)