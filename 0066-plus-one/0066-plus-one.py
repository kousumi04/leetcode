class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        num=int("".join(map(str,digits)))
        newNum=num+1
        new=[]
        for dig in str(newNum):
            new.append(int(dig))
        return new 
