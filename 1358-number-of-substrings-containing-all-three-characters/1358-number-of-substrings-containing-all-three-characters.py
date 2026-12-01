class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        
        n = len(s)
        
        d = defaultdict(int)
        left = 0
        cnt = 0
        for right in range(n) :

            curr = s[right]
            d[curr] += 1

            while len(d) == 3 :
                val = s[left]
                d[val] -= 1
                cnt += (n-right)
                if d[val] == 0 :
                    del d[val]
                
                left += 1
            

        return cnt

