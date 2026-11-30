class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # 1:36-2:35
        # sliding window (l,r)
        # track each char in seen dict mapped to idx
        # once dupe of a known_char found, remove known_char from set (including previously added mappings of chars that came BEFORE the known_char), count len, push l ptr
        # repeat
        
        # ex: abccdef -> cdef
        # ex: cbabcdef -> abcdef
        seen={} # Space O(K) where K is unique chars 
        curr_len=0
        max_len=0
        l=0
        # { a:0 } max=0 len=1 l=0,r=0
        # { a:0, b:1 } max=0 len=2 l=0,r=1
        # { a:0, b:1, c:2 } max=0 len=3 l=0,r=2
        # { a:0, b:1, c:3 } max=3 len=1 l=2+1,r=3

        # { c:0 } max=0 len=1 l=0,r=0
        # { c:0, b:1 } max=0 len=2 l=0,r=1
        # { c:0, b:1, a:2 } max=0 len=3 l=0,r=2
        # { a:2, b:3 } (dupe=b) max=3 len=2 l=1+1=2,r=3 (old_l=0,new_l=2)
        # { a:2, b:3, c:4 } max=3 len=3 l=2,r=4
        # { a:2, b:3, c:4, e:5 } max=3 len=4 l=2,r=5
        # { a:2, b:3, c:4, d:5, e:6 } max=3 len=5 l=2,r=6
        # { a:2, b:3, c:4, d:5, e:6, f:7 } max=3 len=6 l=2,r=7
        # return 6

        for r,rc in enumerate(s): # Time O(N)
            if rc in seen: # if rc==dupe
                # update l to where a dupe no longer exists in window
                # (so position of first instance of char + 1)
                # print("dupe found at ", r)
                # we must remove all maps of chars including AND before known_char
                old_l=l
                new_l=seen[rc]+1
                l=new_l
                # Time O(N-1) since if ex: abcc, then have to remove a b and c
                for i in range(old_l,new_l,1):
                    curr_char=s[i]
                    del seen[curr_char]
                    # print(f'deleted {curr_char} at {i}. seen={seen}')

                max_len=max(max_len, curr_len) # store max_len

            seen[rc]=r # update rc:idx map
            # print(f'seen: {seen}')
            curr_len=(r-l)+1 # update curr_len
            # print(f'curr_len: {curr_len}')
        return max(max_len, curr_len)

        # Overall: Time O(N), Space O(K)


                
                


            
        