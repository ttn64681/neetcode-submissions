class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # ex: cbabcdef -> abcdef
        seen=set() # Space O(N)
        curr_len=0
        max_len=0
        l=0
        # { c:0 } max=0 len=1 l=0,r=0
        # { c:0, b:1 } max=0 len=2 l=0,r=1
        # { c:0, b:1, a:2 } max=0 len=3 l=0,r=2
        # { a:2, b:3 } max=3 len=2 l=2,r=3
        # { a:2, b:3, c:4 } max=3 len=3 l=2,r=4

        for r,rc in enumerate(s): # Time O(N)
            while rc in seen: # if rc==dupe
                seen.remove(s[l])
                l+=1
            seen.add(rc)
            max_len=max(max_len, curr_len)
            curr_len=(r-l)+1
        return max(max_len, curr_len)

        # Overall: Time O(N), Space O(N)


                
                


            
        