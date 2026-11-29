class Solution:
    def beautySum(self, s: str) -> int:
        n = len(s)
        ans = 0
        for i in range(n):
            freq = [0]*26
            for j in range(i,n):
                ch = s[j]
                freq[ord(ch)-ord("a")] += 1
                maxi = -1e9
                mini = 1e9
                for k in range(26):
                    if freq[k] > 0 :
                        mini = min(mini,freq[k])
                        maxi = max(maxi,freq[k])
                ans += (maxi-mini)
        return ans