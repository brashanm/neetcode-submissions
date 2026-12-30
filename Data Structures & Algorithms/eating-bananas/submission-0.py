class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # We need to find minimum k
        # We're given piles with different number of bananas
        # We're given the number of hours available
        # We know that len(piles) <= h
        # max bananas-per-hour is max(piles)
        # min is 1 banana per hour
        # We need to find the "target" that's the sweet spot where we can eat all the bananas in h hours

        left = 1
        right = max(piles)

        answer = right

        while left <= right:
            middle = (left + right) // 2

            hours = 0
            for p in piles:
                hours += math.ceil(float(p) / middle)
            
            if hours <= h:
                answer = middle
                right = middle - 1
            else:
                left = middle + 1
        return answer
                



