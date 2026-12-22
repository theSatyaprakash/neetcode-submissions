class Solution:
    def countBits(self, n: int) -> List[int]:
        r=[]
        for i in range(n+1):
            c=0
            while i:
                i&=i-1
                c+=1
            r.append(c)
        return r