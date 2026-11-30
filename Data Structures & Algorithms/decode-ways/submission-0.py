class Solution:
    def numDecodings(self, s: str) -> int:

        visited = dict()
        mapping = {str(i): chr(64 + i) for i in range(1, 27)}
        def recur(start):
            if start == len(s):
                return 1
            if start in visited:
                return visited[start]
            
            count = 0
            for i in [1,2]:
                if start+i <= len(s) and s[start: start+i] in mapping:
                    count+= recur(start+i)
            
            visited[start] = count
            return count

        return recur(0)
        