class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = {}
        for task in tasks:
            if task in freq:
                freq[task] += 1
            else:
                freq[task] = 1
            

        maxHeap = [-value for value in freq.values()]
        heapq.heapify(maxHeap)

        time = 0
        queue = deque()

        while maxHeap or queue:
            time += 1
            if not maxHeap:
                time = queue[0][1]
            else:
                count = 1 + heapq.heappop(maxHeap)
                if count:
                    queue.append([count, time + n])
                
            if queue and queue[0][1] == time:
                heapq.heappush(maxHeap, queue.popleft()[0])
        return time



