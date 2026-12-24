class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        from collections import defaultdict

        indegree = {}
        adjacency_list = defaultdict(list)

        for i in range(numCourses):
            indegree[i] = 0

        for u,v in prerequisites:
            adjacency_list[v].append(u)
            indegree[u] += 1

        queue = [node  for node in indegree if indegree[node] == 0]
        topo_sort = [] 
        while queue:
            n = queue.pop(0)
            topo_sort.append(n)
            for neighbor in adjacency_list[n]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
        return len(topo_sort) == numCourses