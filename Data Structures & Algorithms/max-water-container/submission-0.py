class Solution:
    def maxArea(self, heights: List[int]) -> int: #here each value represents height and width is right-left
        n=len(heights)
        left=0
        right=n-1
        best_area=0
        while(left<=right):
            width=right-left
            min_val=min(heights[left],heights[right]) ##height
            curr_area=width*min_val
            if(curr_area>best_area):
                best_area=curr_area
            if(heights[left]>heights[right]):
                right-=1
            else:
                left+=1
        return best_area


        
        