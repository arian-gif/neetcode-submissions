class Node:
    def __init__(self,key,val,nxt=None,prev=None):
        self.key = key
        self.val = val
        self.nxt = nxt
        self.prev = prev

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node(key=0,val=0)
        self.tail = Node(key=0,val=0)
        self.head.prev = self.tail
        self.tail.nxt = self.head
    def remove(self,node):
        node.prev.nxt = node.nxt
        node.nxt.prev = node.prev
    def update_mru(self,node):
        curr_mru = self.head.prev

        curr_mru.nxt = node
        node.prev = curr_mru

        node.nxt = self.head
        self.head.prev = node

    def get(self, key: int) -> int:
        if key in self.cache:
            curr = self.cache[key]
            self.remove(curr)
            self.update_mru(curr)
            return curr.val
        else:
            return -1
    def put(self, key: int, value: int) -> None:
        curr = Node(key,value)
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key]= curr
        self.update_mru(curr)

        if len(self.cache) > self.capacity:
            lru = self.tail.nxt
            self.remove(lru)
            del self.cache[lru.key]
            
        

        
