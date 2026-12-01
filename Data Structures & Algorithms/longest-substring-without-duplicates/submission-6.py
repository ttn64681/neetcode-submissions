class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # ex: cbabcdef -> abcdef
        seen=set() # Space O(N)
        curr_len=0
        max_len=0
        l=0
        for r,rc in enumerate(s): # Time O(N)
            while rc in seen: # if rc==dupe
                seen.remove(s[l])
                l+=1
            seen.add(rc)
            max_len=max(max_len, curr_len)
            curr_len=(r-l)+1
        return max(max_len, curr_len)

        # Overall: Time O(N), Space O(N)


                
                


            
        