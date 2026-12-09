class Solution:
    def numDecodings(self, s: str) -> int:
        def decode(i):
            if i == len(s):
                return 1
            if s[i] == '0':
                return 0
            
            #take 1 digit: s[i]
            res = decode(i + 1)
            
            #take 2 digits: s[i] and s[i+1]
            if i + 1 < len(s) and int(s[i: i + 2]) >= 10 and int(s[i: i+2]) <= 26:
                res += decode(i + 2)
            return res
        return decode(0)

