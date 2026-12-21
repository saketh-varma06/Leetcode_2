class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        visited=[False]*n
        adjList=[[] *n for i in range(n)]
        for i in range(len(edges)):
            src=edges[i][0]
            dest=edges[i][1]
            adjList[src].append(dest)
            adjList[dest].append(src)
        return self.path(visited,adjList,destination,source)
    def path(self,visited,edges,destination,node):
        if node==destination:
            return True
        visited[node] = True
        for neighbour in edges[node]:
            if not visited[neighbour]:
                if self.path(visited, edges, destination, neighbour):
                    return True
        return False 