# 217. Contains Duplicate (Easy)
# Idea: a set remembers numbers already seen; if a number is already in it, it's a duplicate.
# Time O(n), Space O(n)

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = set()
        for i in range(len(nums)):
            if nums[i] in seen:
                return True
            else:
                seen.add(nums[i])
        return False
