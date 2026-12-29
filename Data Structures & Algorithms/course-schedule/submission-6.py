class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for i in range(numCourses)]
        indegree = [0] * numCourses
        for src, dst in prerequisites:
            indegree[dst] += 1
            adj[src].append(dst)
        q = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        finish = 0
        while q:
            node = q.popleft()
            finish += 1
            for j in adj[node]:
                indegree[j] -= 1
                if indegree[j] == 0:
                    q.append(j)
        return finish == numCourses