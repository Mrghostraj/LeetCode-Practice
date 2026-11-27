class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n =len(nums)
        for i in range(1, n+1):
            if i in nums:
                continue
            else:
                return i
        return 0
        