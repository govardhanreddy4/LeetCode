class Solution:
    def frequencySort(self, s: str) -> str:      
        s_map={}
        for i in range(len(s)):
            if s[i] in s_map:
                s_map[s[i]]+=1
            else:
                s_map[s[i]]=1  
        
        sorted_chars=sorted(s_map, key = lambda ch: s_map[ch],reverse=True)
        result=""
        for ch in sorted_chars:
            result+=ch*s_map[ch]

        return result


