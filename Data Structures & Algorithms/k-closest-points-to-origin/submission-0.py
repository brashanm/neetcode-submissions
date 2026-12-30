class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def calculateDistance(x, y):
            return math.sqrt((x ** 2) + (y ** 2))

        minHeap = []
        heapq.heapify(minHeap)

        for point in points:
            x, y = point
            distance = calculateDistance(x, y)
            heapq.heappush(minHeap, [distance, x, y])

        answer = []
        while k > 0:
            distance, x, y = heapq.heappop(minHeap)
            answer.append([x, y])
            k -= 1
        
        return answer

        

