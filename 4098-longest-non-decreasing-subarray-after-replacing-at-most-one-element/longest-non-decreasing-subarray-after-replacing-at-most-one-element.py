class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 1:
            return n

        left = [1] * n
        right = [1] * n

        # Longest non-decreasing subarray ending at i
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # Longest non-decreasing subarray starting at i
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # No replacement needed
        answer = max(left)

        # Try replacing nums[i]
        for i in range(n):
            current = 1

            if i > 0:
                current += left[i - 1]

            if i + 1 < n:
                current += right[i + 1]

            # If both sides exist, the replacement must connect them.
            # This is possible only when left value <= right value.
            if i > 0 and i + 1 < n and nums[i - 1] > nums[i + 1]:
                current = 1 + max(left[i - 1], right[i + 1])

            answer = max(answer, current)

        return answer