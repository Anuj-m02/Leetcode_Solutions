class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        
        ab = math.lcm(a,b)
        ac = math.lcm(a,c)
        bc = math.lcm(b,c)
        abc = math.lcm(a,b,c)

        def count_ugly(k) :
            return (k//a) + (k//b) + (k//c) - (k//ab) - (k//ac) - (k//bc) + (k//abc)
        

        left = 1
        right = int(2e9)

        while left < right :
            mid = left + (right-left)//2

            if count_ugly(mid) >= n :
                right = mid
            else :
                left = mid+1
        
        return left
