class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pair=[[p,s] for p,s in zip(position,speed)]
        stack=[]
        for p,s in sorted(pair)[::-1]: # firsts sorts in ascending order and access them from last. it will be sorted by p so we will start with the one near to our destination
               time=(target-p)/s
               stack.append(time)
               if len(stack)>=2 and stack[-1]<=stack[-2]:
                    stack.pop()
        return len(stack)
        