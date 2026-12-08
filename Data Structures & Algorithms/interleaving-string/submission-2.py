class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
            N = len(s3)
            s1_len = len(s1)
            s2_len = len(s2)
            if s1_len + s2_len != N:
                return False
            memo = dict()
            def recur(i, j):
                if i == s1_len and j == s2_len:
                    return True
                if (i, j) in memo:
                    return memo[(i,j)]
                k = i+j 
                if i < s1_len and s1[i] == s3[k] and recur(i+1, j) :
                    memo[(i,j)] = True
                    return True
                if j < s2_len and s2[j] == s3[k] and recur(i, j+1):
                    memo[(i,j)] = True
                    return True
                memo[(i,j)] = False
                return False

            return recur(0,0)


        