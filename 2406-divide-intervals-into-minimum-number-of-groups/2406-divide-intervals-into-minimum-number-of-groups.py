class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        events = defaultdict(int)
        for start, end in intervals:
            events[start] += 1
            events[end+1] -= 1
        
        active = 0
        max_active = 0
        for _, count in sorted(events.items()):
            active += count

            max_active = max(active, max_active)

        return max_active

        