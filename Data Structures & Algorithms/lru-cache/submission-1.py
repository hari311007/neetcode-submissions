# d = {10: "A", 20: "B", 30: "C"}

# it = iter(d)

# print(next(it))
# print(next(it))
# print(next(it))
class LRUCache:

    def __init__(self, capacity: int):
        self.hash_map={}
        self.capacity=capacity
        

    def get(self, key: int) -> int:
        if key not in self.hash_map: #we used the insertion property of the hash_map like if a new elt is inserted , it will be at last so it shows that the elt is recently used. 
            return -1
        
        value=self.hash_map.pop(key)
        self.hash_map[key]=value
        return value

    def put(self, key: int, value: int) -> None:
        if key in self.hash_map:
            self.hash_map.pop(key)
        elif len(self.hash_map)>=self.capacity:
            first_key=next(iter(self.hash_map)) #iterator usually starts before first elt so next(iter(dict)) returns the first elt
            self.hash_map.pop(first_key)
        self.hash_map[key]=value


        
        
