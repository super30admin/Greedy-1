class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0

        for i in range(len(nums)):

            # Current index is unreachable
            if i > farthest:
                return False

            # Update the maximum reachable index
            farthest = max(farthest, i + nums[i])

            # Check if the last index is reachable
            if farthest >= len(nums) - 1:
                return True

        return True


# Time Complexity: O(n)
# We traverse the array at most once.
# Each iteration performs constant-time operations.

# Space Complexity: O(1)
# We only maintain a few variables.
# No additional data structures are used.