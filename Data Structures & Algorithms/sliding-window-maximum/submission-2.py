class Solution:
    def maxSlidingWindow(self, nums:List[int],k:int)->List[int]:
        dq=collections.deque()#stores indices
        result=[]
        for i in range(len(nums)):
            if dq and dq[0]<=i-k: #checks and removes the index which is out of the current window
                dq.popleft()
            while dq and nums[dq[-1]]<nums[i]:#pops the index whose value  is smaller then the current elt 
                dq.pop()
            dq.append(i)
            if i>=k-1:
                result.append(nums[dq[0]])
        return result
            
            
        