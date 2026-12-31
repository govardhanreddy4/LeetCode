class Solution:
    def frequencySort(self, s: str) -> str:      
        s_map={}
        for i in range(len(s)):
            if s[i] in s_map:
                s_map[s[i]]+=1
            else:
                s_map[s[i]]=1  
        result=""
        while s_map:
            max_freq=0
            max_char=""
            for ch in s_map:
                if s_map[ch]>max_freq:
                    max_freq=s_map[ch]
                    max_char=ch
            while max_freq>0:
                result+=max_char
                max_freq-=1
            del s_map[max_char]

        return result


