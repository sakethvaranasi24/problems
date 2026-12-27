class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while x < 100:
            if x < 70:
                cost = fastRate
            else:
                cost = slowRate
            if t < cost:
                break
            t -= cost
            x += 1
        return x