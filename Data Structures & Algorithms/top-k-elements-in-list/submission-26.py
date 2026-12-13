class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        k most frequent

        get a freq of each number

        add the number to max heap
        """

        freq = Counter(nums)
        heap = []

        for num , val in freq.items():
            heapq.heappush(heap, (-val, num))

        res = []
        for _ in range(k):
            res.append(heapq.heappop(heap)[-1])

        return res