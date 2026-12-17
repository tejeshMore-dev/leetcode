class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        events = defaultdict(int)
        for start, end in intervals:
            events[start] += 1
            events[end+1] -= 1
        
        total_active = 0
        max_active = 0
        sorted_evets = dict(sorted(events.items()))
        for _, count in sorted_evets.items():
            total_active += count

            max_active = max(total_active, max_active)

        return max_active

        