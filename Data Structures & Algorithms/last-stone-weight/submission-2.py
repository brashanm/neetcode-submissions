class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            firstRock = abs(heapq.heappop(stones))
            secondRock = abs(heapq.heappop(stones))
            if firstRock == secondRock:
                continue
            else:
                heapq.heappush(stones, 0 - abs(firstRock - secondRock))

        if not stones:
            return 0
        else:
            return abs(stones[0])