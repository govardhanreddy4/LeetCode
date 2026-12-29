class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:

        prefix=""

        first=strs[0]
        for i in range(len(strs[0])):
            ch=first[i]
            for j in range(1,len(strs)):
                if len(strs[j])<=i or strs[j][i]!=ch:
                    return prefix
            prefix+=ch

        return prefix

        