class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # 1:36-2:35
        seen={} # Space O(K) where K is unique chars 
        curr_len=0
        max_len=0
        l=0
        for r,rc in enumerate(s): # Time O(N)
            if rc in seen: # if rc==dupe
                old_l=l
                new_l=seen[rc]+1
                l=new_l
                for i in range(old_l,new_l,1):
                    curr_char=s[i]
                    del seen[curr_char]
                max_len=max(max_len, curr_len) # store max_len
            seen[rc]=r # update rc:idx map
            curr_len=(r-l)+1 # update curr_len
        return max(max_len, curr_len)


                
                


            
        