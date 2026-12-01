class dsu:
    def __init__(self, n):
        self.parent = [i for i in range(n+1)]
        self.rank = [1 for _ in range(n+1)]

    def findParent(self,i):
        if i != self.parent[i]:
            self.parent[i] = self.findParent(self.parent[i])
        return self.parent[i]

    def unionByRank(self,pi, pj):
        if self.rank[pi] >= self.rank[pj]:
            self.rank[pi] +=1
            self.parent[pj] = pi
        else:
            self.rank[pj] +=1
            self.parent[pi] = pj
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        unionfind = dsu(len(edges))
        result = list()
        for a, b in edges:
            pa = unionfind.findParent(a)
            pb = unionfind.findParent(b)
            if pa == pb:
                result = [a,b]
                continue
            unionfind.unionByRank(pa, pb)
        return result
        