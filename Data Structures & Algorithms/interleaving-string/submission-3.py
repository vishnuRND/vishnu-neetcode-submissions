class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
            K = len(s3)
            M = len(s1)
            N = len(s2)
            if M + N != K:
                return False
    
            dp = [ False ] * (N+1)
            dp[N] = True
            for i in range(M , -1, -1):
                curr_dp = [False] * (N+1)
                if i == M:
                    curr_dp[N] = True

                for j in range(N, -1, -1):
                    if i < M and s1[i] == s3[i+j] and dp[j]:
                        curr_dp[j] = True
                    if j < N and s2[j] == s3[i+j] and curr_dp[j+1]:
                        curr_dp[j] = True
                dp = curr_dp
            
            return dp[0]


        