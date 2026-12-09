class Solution:
    def minWindow(self, s: str, t: str) -> str:

        count = {}

        for ch in t:
            count[ch] = count.get(ch, 0) + 1

        left = 0
        have = 0
        required = len(t)

        min_len = float('inf')
        start = 0

        for right in range(len(s)):

            ch = s[right]

            if ch in count:
                if count[ch] > 0:
                    have += 1

                count[ch] -= 1

            while have == required:

                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    start = left

                left_ch = s[left]

                if left_ch in count:
                    count[left_ch] += 1

                    if count[left_ch] > 0:
                        have -= 1

                left += 1

        if min_len == float('inf'):
            return ""

        return s[start:start + min_len]
        