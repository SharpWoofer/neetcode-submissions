class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        if not piles: return 0
        largest_pile = 0
        for i in range(len(piles)):
            largest_pile = max(largest_pile, piles[i])
        high = largest_pile
        low = 1
        lowest_k = largest_pile
        while low <= high:
            mid = (low + high) // 2
            if self.enough(mid, piles) > h:
                low = mid + 1
            elif self.enough(mid, piles) <= h:
                lowest_k = min(lowest_k, mid)
                high = mid - 1
        return lowest_k

    def enough(self, val, piles):
        total_time = 0
        for i in range(len(piles)):
            total_time += math.ceil(piles[i] / val)
        return total_time