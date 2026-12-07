class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen={}
        best_length=0
        n=len(s)
        left=0

        for right in range(0,n):
            if s[right] in seen and seen[s[right]]>=left:
                left=seen[s[right]] +1
            seen[s[right]]=right
            best_length=max(best_length,right-left+1)
        return best_length
        

        
        