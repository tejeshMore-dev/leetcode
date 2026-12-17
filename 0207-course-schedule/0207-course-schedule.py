class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph: dict[int, list[int]] = defaultdict(list)
        indegree: list[int] = [0] * numCourses

        for u, v in prerequisites:
            graph[v].append(u)
            indegree[u] += 1
        
        zero_indegree_queue = deque()
        zero_indegree_nodes = 0
        for node in range(numCourses):
            if indegree[node] == 0:
                zero_indegree_queue.append(node)

        zero_indegree_nodes += len(zero_indegree_queue)
        while zero_indegree_queue:
            node = zero_indegree_queue.popleft()

            for nei in graph[node]:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    zero_indegree_queue.append(nei)
                    zero_indegree_nodes += 1
        
        return zero_indegree_nodes == numCourses
        
        
        



        