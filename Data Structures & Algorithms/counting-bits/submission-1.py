class Solution:
    def countBits(self, n: int) -> List[int]:
        """r=[]
        for i in range(n+1):
            c=0
            while i:
                i&=i-1
                c+=1
            r.append(c)
        return r"""
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            dp[i] = dp[i & (i - 1)] + 1
        return dp