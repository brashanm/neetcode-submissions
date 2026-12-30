import heapq
class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.maxHeap = [-n for n in nums]
        self.k = k
        heapq.heapify(self.maxHeap)

    def add(self, val: int) -> int:
        heapq.heappush(self.maxHeap, -val)
        check = []
        res = 0
        for _ in range(self.k - 1):
            if self.maxHeap:
                check.append(heapq.heappop(self.maxHeap))
        

        if self.maxHeap:
            res = 0 - self.maxHeap[0]
        
        for num in check:
            heapq.heappush(self.maxHeap, num)
        
        return res
