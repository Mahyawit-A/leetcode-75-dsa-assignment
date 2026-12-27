import heapq
class Solution:
    def maxScore(self, nums1: list[int], nums2: list[int], k: int) -> int:
        pairs = sorted(zip(nums2, nums1), reverse=True)
        heap = []
        total = 0
        answer = 0
        for num2, num1 in pairs:
            heapq.heappush(heap, num1)
            total += num1

            if len(heap) > k:
                smallest = heapq.heappop(heap)
                total -= smallest
            if len(heap) == k:
                score = total * num2
                answer = max(answer, score)
        return answer
       