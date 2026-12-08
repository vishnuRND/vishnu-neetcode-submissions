class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

        result = 0
        graph = defaultdict(list)
        N = len(points)
        for i in range(N):
            xi, yi = points[i]
            for j in range(i+1, N):
                xj, yj = points[j]
                dist = abs(xi-xj)+abs(yi-yj)
                graph[i].append([j,dist])
                graph[j].append([i, dist])

        visited = set()
        queue = [[0,0]]
        while len(visited) < N:
            cost, i = heapq.heappop(queue)
            if i in visited:
                continue
            visited.add(i)
            result += cost
            for child, ccost in graph[i]:
                if child not in visited:
                    heapq.heappush(queue, [ccost, child])
            
        return result
         
        