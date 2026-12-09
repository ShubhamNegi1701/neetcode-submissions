class Solution:
    def numDecodings(self, s: str) -> int:
        memo = {}

        def decode(i):
            if i in memo:
                return memo[i]
            if i == len(s):
                return 1
            if s[i] == '0':
                return 0

            # 1 digit
            res = decode(i + 1)

            # 2 digits
            if i + 1 < len(s) and 10 <= int(s[i:i+2]) <= 26:
                res += decode(i + 2)

            memo[i] = res
            return res

        return decode(0)

