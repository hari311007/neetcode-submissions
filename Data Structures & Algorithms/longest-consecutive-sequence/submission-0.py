class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        nums.sort()
        curr_len = 1
        best_len = 1

        for i in range(len(nums) - 1):
            if nums[i + 1] == nums[i]:
                # Duplicate value: does not extend or break the streak
                continue
            if nums[i + 1] == nums[i] + 1:
                curr_len += 1
                if curr_len > best_len:
                    best_len = curr_len
            else:
                curr_len = 1

        return best_len
        