class Solution:
    def addBinary(self, a: str, b: str) -> str:
        carry=0
        res=[]
        total=0
        i=len(a)-1
        j=len(b)-1
        while i>=0 or j>=0 or carry:
            dig1=int(a[i]) if i>=0 else 0
            dig2=int(b[j]) if j>=0 else 0
            total=dig1+dig2+carry
            dig=total%2
            carry=total//2
            res.append(str(dig))
            i-=1
            j-=1
        return "".join(res[::-1])
