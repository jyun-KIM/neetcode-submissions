class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l,r,output=0,0,0
        window=set()

        while r<len(s):
            if s[r] in window:
                while s[r] in window:
                    window.discard(s[l])
                    l+=1
            window.add(s[r])
            output=max(output, r-l+1)
            r+=1
        return output
