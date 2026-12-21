class TimeMap:

    def __init__(self):
        self.store={}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key]=[]
        self.store[key].append((timestamp,value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        arr=self.store[key] #copies the entire list of that particular key
        l=0
        r=len(arr)-1 #search elt is timestamp
        result=""
       
        while(l<=r):
            mid=l+(r-l)//2
            if arr[mid][0]==timestamp:   #refers the middle tuple and its first value
                result=arr[mid][1]
                return result
            elif arr[mid][0]<timestamp:
                result=arr[mid][1]
                l=mid+1
            else:
                r=mid-1
        return result
                


        
