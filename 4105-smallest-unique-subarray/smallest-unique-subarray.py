from typing import List
from collections import Counter
import random

class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        M1, M2 = 1_000_000_007, 998_244_353
        B1 = random.randint(100_003, M1 - 1)
        B2 = random.randint(100_003, M2 - 1)

        # Prefix hashes and powers for both moduli
        h1 = [0] * (n + 1); h2 = [0] * (n + 1)
        p1 = [1] * (n + 1); p2 = [1] * (n + 1)
        for i, x in enumerate(nums):
            h1[i + 1] = (h1[i] * B1 + x) % M1
            h2[i + 1] = (h2[i] * B2 + x) % M2
            p1[i + 1] = p1[i] * B1 % M1
            p2[i + 1] = p2[i] * B2 % M2

        def has_unique(L: int) -> bool:
            pl1, pl2 = p1[L], p2[L]
            cnt = Counter(
                ((h1[i + L] - h1[i] * pl1) % M1) * M2 + (h2[i + L] - h2[i] * pl2) % M2
                for i in range(n - L + 1)
            )
            return any(v == 1 for v in cnt.values())

        lo, hi = 1, n  # hi always works (the whole array is unique)
        while lo < hi:
            mid = (lo + hi) // 2
            if has_unique(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo