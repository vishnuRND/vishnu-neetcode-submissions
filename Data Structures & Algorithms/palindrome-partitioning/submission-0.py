class Solution:
    def partition(self, s: str) -> List[List[str]]:


        result = list()
        def isPalin(start, end):
            while start <= end:
                if s[start] != s[end]:
                    return False
                start+=1
                end-=1
            return True
        n = len(s)
        def recur(start, path):
            if start == len(s):
                    result.append(path[:])
                    return
            for i in range(start, n):
                if isPalin(start, i):
                    recur(i+1, path+[s[start:i+1]])
        recur(0,[])
        return result