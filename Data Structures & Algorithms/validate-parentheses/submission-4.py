class Solution:
    def isValid(self, s: str) -> bool:
        a=[]
        for i in range(len(s)):
            if s[i]=="[" or s[i]=="{" or s[i]=="(":
                a.append(s[i])
            elif (
                not a
                or (s[i] == "]" and a[-1] != "[")
                or (s[i] == "}" and a[-1] != "{")
                or (s[i] == ")" and a[-1] != "(")
            ):
                return False
            else:
                a.pop()
        return len(a)==0       