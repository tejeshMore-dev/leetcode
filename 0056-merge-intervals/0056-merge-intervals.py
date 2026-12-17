class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key= lambda x: x[0])
        N: int = len(intervals)
        ans: list = []

        if N == 0:
            return ans

        ans.append(intervals[0])

        for i in range(1, N):
            start, end = intervals[i]
            l_start, l_end = ans[-1]
           
            if start <= l_end:
                ans[-1][1] = max(l_end, end)
            else:
                ans.append([start, end]) 
        
        return ans