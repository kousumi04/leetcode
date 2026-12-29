class Solution:
    def sortVowels(self, s: str) -> str:
        justVowels=[]
        vowels="aeiouAEIOU"
        for i in s:
            if i in vowels:
                justVowels.append(i)
        justVowels.sort()
        j=0
        res=list(s)
        for i in range(len(res)):
            if res[i] in vowels:
                res[i]=justVowels[j]
                j+=1
        return "".join(res)


