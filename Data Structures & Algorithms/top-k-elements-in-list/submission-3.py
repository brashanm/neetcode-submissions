class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = dict()

        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        

        # {1: 1, 2: 2, 3: 3}

        heap = []
        heapq.heapify(heap)
        for key, value in freq.items():
            heapq.heappush(heap, (-value, key))
        
        solution = []
        for i in range(k):
            popped = heapq.heappop(heap)
            solution.append(popped[1])

        return solution