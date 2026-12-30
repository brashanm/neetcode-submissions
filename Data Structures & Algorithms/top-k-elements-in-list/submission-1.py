class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        buckets = [[] for i in range(len(nums) + 1)]
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        for (key, value) in freq.items():
            buckets[value].append(key)

        result = []
        for index in range(len(buckets) - 1, -1, -1):
            result.extend(buckets[index])
            if len(result) >= k:
                break
        return result