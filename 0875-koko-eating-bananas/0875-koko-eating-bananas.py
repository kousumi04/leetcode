class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        minSpeed, maxSpeed=1, max(piles)
        while minSpeed<maxSpeed:
            mid=minSpeed+(maxSpeed-minSpeed)//2
            if self.canEat(piles, h, mid):
                maxSpeed=mid
            else:
                minSpeed=mid+1
        return minSpeed
    def canEat(self,piles, h, speed):
        hours=0
        for pile in piles:
            hours+=math.ceil(pile/speed)
        return hours<=h