
class Solution:
    def arrayChange(self, nums, operations):
        # Store number and its index
        mp = {}

        for i in range(len(nums)):
            mp[nums[i]] = i

        # Apply operations
        for old, new in operations:
            idx = mp[old]

            nums[idx] = new

            del mp[old]
            mp[new] = idx

        return nums
