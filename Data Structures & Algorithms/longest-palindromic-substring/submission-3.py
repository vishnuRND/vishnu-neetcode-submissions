class Solution:
    def longestPalindrome(self, s: str) -> str:

        len_s = len(s)
        dp = [[False for _ in range(len_s)] for _ in range(len_s)]

        result = s[0]
        for i in range(len_s):
            dp[i][i] = True

        for j in range(len_s):
            for i in range(len_s):
                if i!=j:
                    if s[i] == s[j]:
                        dp[i][j] = dp[i+1][j-1] if (i+1 <= j-1 and i+1 < len_s and j-1 >=0) else True
                    else:
                        dp[i][j] = False
                    if dp[i][j] and len(result) < j-i+1:
                        result = s[i:j+1]
        return result
        