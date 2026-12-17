class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        counter: dict[str, int] = defaultdict(int)
        left: int = 0
        N: int = len(s)
        ans: int = 1

        if N <= 1:
            return N

        for right in range(N):
            char = s[right]
            counter[char] += 1

            while left <= right and counter[char] > 1:
                del_char = s[left]
                counter[del_char] -= 1
                left += 1

            ans = max(ans, right - left + 1)

        return ans