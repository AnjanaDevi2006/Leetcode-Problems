class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        premap = defaultdict(list)
        for crs, preq in prerequisites:
            premap[crs].append(preq)

        visited = set()

        # Traverse the graph
        def dfs(crs: int) -> bool:
            if crs in visited:
                return False
            if premap[crs] == []:
                return True

            visited.add(crs)
            for preq in premap[crs]:
                if not dfs(preq):
                    return False

            visited.remove(crs)
            premap[crs] = []
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return False

        return True