class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

        prices = [float("inf") for _ in range(n)]
        prices[src] = 0 
        graph = defaultdict(list)
        for u, v, w in flights:
            graph[u].append([v, w])

        queue = deque([(0, src, 0)])


        while queue:
                price, src, stops = queue.popleft()
                if stops > k:
                    continue
                for target, dst_price in graph[src]:
                    curr_price = price + dst_price
                    if curr_price < prices[target]:
                        prices[target] = curr_price
                        queue.append((curr_price, target, stops+1))
        return prices[dst] if prices[dst]!= float("inf") else -1       