class Solution:
    def reverse(self, x: int) -> int:
        MIN_INT, MAX_INT = -2**31, 2**31 - 1
        sign = -1 if x < 0 else 1
        n = abs(x)
        rev = 0
        limit = MAX_INT if sign == 1 else 2**31
        max_div = limit // 10
        max_mod = limit % 10
        while n != 0:
            digit = n % 10
            n //= 10
            if rev > max_div or (rev == max_div and digit > max_mod):
                return 0
            rev = rev * 10 + digit
        rev *= sign
        return rev if MIN_INT <= rev <= MAX_INT else 0