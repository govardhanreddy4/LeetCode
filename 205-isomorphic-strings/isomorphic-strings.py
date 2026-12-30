class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        A={}
        B={}

        for i in range(len(s)):

            if s[i] in A and A[s[i]]!=t[i]:
                return False
            
            if t[i] in B and B[t[i]]!=s[i]:
                return False

            A[s[i]]=t[i]
            B[t[i]]=s[i]

        return True


        