class Solution:
    def candy(self, ratings: List[int]) -> int:
        total = 1
        up = 0
        down = 0
        peak = 0

        for i in range(1, len(ratings)):

            # Case 1: Increasing ratings (uphill)
            if ratings[i] > ratings[i - 1]:
                up += 1
                peak = up
                down = 0

                # Current child needs one more candy
                # than the previous child
                total += 1 + up

            # Case 2: Equal ratings (flat)
            elif ratings[i] == ratings[i - 1]:

                # Reset all slope counters
                up = down = peak = 0

                # Current child needs only one candy
                total += 1

            # Case 3: Decreasing ratings (downhill)
            else:
                up = 0
                down += 1

                # Account for the current child and
                # adjustments to previous children
                total += 1 + down

                # If the peak already has enough candies,
                # avoid counting an unnecessary extra candy
                if peak >= down:
                    total -= 1

        return total


# Time Complexity: O(n)
# We traverse the ratings array exactly once.
# Each iteration performs constant-time operations.

# Space Complexity: O(1)
# We only maintain four variables: total, up, down, peak.
# No additional arrays or data structures are required.