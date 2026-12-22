class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        indegree=[0]*numCourses
        adj = [[] for i in range(numCourses)]
        for u, v in prerequisites:
            adj[v].append(u)
        for node in adj:
            for n in node:
                indegree[n]+=1
        queue=[]
        res=[]
        for node in range(len(indegree)):
            if indegree[node]==0:
                queue.append(node)
        while queue:
            cur=queue.pop(0)
            res.append(cur)
            for n in adj[cur]:
                indegree[n]-=1
                if indegree[n]==0:
                    queue.append(n)
        return len(res)==numCourses