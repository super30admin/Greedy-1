class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps = 0
        current_end = 0
        farthest = 0

        # Exclude the last index because no jump is needed
        # after reaching the destination
        for i in range(len(nums) - 1):

            # Maximum reachable index with the next jump
            farthest = max(farthest, i + nums[i])

            # Finished exploring the current jump range
            if i == current_end:

                # Take another jump
                jumps += 1

                # Expand the boundary for the next jump
                current_end = farthest

        return jumps


# Time Complexity: O(n)
# We traverse the array once, excluding the last element.
# Each iteration performs constant-time operations.

# Space Complexity: O(1)
# We only maintain jumps, current_end, and farthest.
# No additional arrays or queues are required.