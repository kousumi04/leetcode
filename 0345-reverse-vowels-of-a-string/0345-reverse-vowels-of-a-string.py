class Solution:
    def reverseVowels(self, s: str) -> str:
        s=list(s)
        low, high=0, len(s)-1
        vowels="aeiouAEIOU"
        if len(s)<=1:
            return "".join(s)
        while low<high:
            if s[low] in vowels and s[high] in vowels:
                s[low], s[high]=s[high], s[low]
                low+=1
                high-=1
            elif s[low] in vowels and s[high] not in vowels:
                high-=1
            else:
                low+=1
        return "".join(s)