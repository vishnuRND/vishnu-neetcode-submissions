class DSU:
        def __init__(self,n):
            self.rank = [1 for _ in range(n)]
            self.parent = [i for i in range(n)]

        def findParent(self, i):
            if i != self.parent[i]:
                self.parent[i] = self.findParent(self.parent[i])
            return self.parent[i]
        
        def unionByRank(self,i,j):
            pi = self.findParent(i)
            pj = self.findParent(j)
            if pi!=pj:
                if self.rank[pi] > self.rank[pj]:
                    self.parent[pj] = pi
                    self.rank[pi] +=1
                else:
                    self.parent[pi] = pj
                    self.rank[pj] += 1
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        dsu = DSU(n)
        for a, b in edges:
            dsu.unionByRank(a,b)
        
        count = 0
        for i in range(n):
            if i == dsu.parent[i]:
                count+=1
        return count