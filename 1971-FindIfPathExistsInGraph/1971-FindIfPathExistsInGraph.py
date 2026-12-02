class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        parent = [i for i in range(n)]
        def union(x, y):
            parentx = find(x)
            parenty = find(y)
            if parentx != parenty:
                parent[parenty] = parentx
        
        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]
        
        for x, y in edges:
            union(x, y)
        
        return find(source) == find(destination)
