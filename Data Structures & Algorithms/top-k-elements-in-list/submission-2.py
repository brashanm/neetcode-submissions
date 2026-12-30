class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        
        myHeap = []
        heapq.heapify(myHeap)
        for number, amount in count.items():
            heapq.heappush(myHeap, (-amount, number))
        
        solution = []
        for _ in range(k):
            solution.append(heapq.heappop(myHeap)[1])
        return solution
