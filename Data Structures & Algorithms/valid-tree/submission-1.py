class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = defaultdict(list)
        count = 0
        visited = set()

        for a , b in edges:
            graph[a].append(b)
            graph[b].append(a)

        queue = deque()
        queue.append([0,None])        

        while queue:
            node,parent = queue.pop()
            if node in visited:
                return False
            visited.add(node)
            count+=1
            for child in graph[node]:
                if child!=parent:
                    queue.append([child,node])

        return True if count ==n else False