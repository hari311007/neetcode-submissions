class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        hash_map={}
        n=len(nums)
        for i in range(0,n):
            if nums[i] in hash_map:
                hash_map[nums[i]]+=1
            else:
                hash_map[nums[i]]=1
        for k,v in hash_map.items():
            if v!=1:
                return k

        