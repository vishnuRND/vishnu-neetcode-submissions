class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        KEYPAD = {
            '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j', 'k', 'l'],
            '6': ['m', 'n', 'o'],
            '7': ['p', 'q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z'],
        }
        result = list()
        def recur(start, curr_str):
            if start == len(digits):
                    result.append(curr_str)
                    return
            for char in KEYPAD[digits[start]]:
                recur(start+1, curr_str+char)
        recur(0, "")
        return result 

            
        