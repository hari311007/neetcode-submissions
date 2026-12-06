class Solution:
    def trap(self, height: List[int]) -> int:
         n=len(height)
         prefix=[0]*n
         suffix=[0]*n
         prefix_max=-1
         prefix[0]=0
         suffix[n-1]=0
         for i in range(1,n):
            if(height[i-1]>prefix_max):
                prefix_max=height[i-1]
                prefix[i]=height[i-1]
            else:
                prefix[i]=prefix_max
         suffix_max=-1
         for i in range(n-2,-1,-1):
            if(height[i+1]>suffix_max):
                suffix_max=height[i+1]
                suffix[i]=height[i+1]
            else:
                suffix[i]=suffix_max
         total=0
         for i in range(0,n):
            trapped=min(prefix[i],suffix[i])
            if trapped>height[i]:
                total+=trapped-height[i]
         return total               

        