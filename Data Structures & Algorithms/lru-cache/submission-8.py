class Node:
    def __init__(self,key,val,prev=None,nxt=None):
        self.key = key
        self.val = val
        self.prev = prev
        self.nxt = nxt

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node(0,0)
        self.tail = Node(0,0)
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
            self.remove(self.cache[key])
            self.update_mru(self.cache[key])
            return self.cache[key].val
        else:
            return -1
        

    def put(self, key: int, value: int) -> None:
        curr = Node(key,value)
        if key in self.cache:
            self.remove(self.cache[key])
        self.update_mru(curr)
        self.cache[key] = curr

        if len(self.cache) > self.capacity:
            lru = self.tail.nxt
            self.remove(lru)
            del self.cache[lru.key]  
