class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        wordset = set(wordDict)
        dp = dict()
        def recur(start):
            if start == len(s):
                return True
            if start in dp:
                return dp[start]
            for i in range(start, len(s)):
                if s[start:i+1] in wordset:
                    if recur(i+1):
                        dp[start] = True
                        return True
            dp[start] = False
            return dp[start]
        
        return recur(0)