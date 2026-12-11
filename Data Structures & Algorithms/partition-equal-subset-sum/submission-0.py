class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2 != 0:
            return False

        target = total // 2
        memo = {}

        def canReach(i, remainingTarget):
            if remainingTarget == 0:
                return True
            if remainingTarget < 0:
                return False
            if remainingTarget != 0 and i == len(nums):
                return False

            if (i, remainingTarget) in memo:
                return memo[(i, remainingTarget)]

            res = canReach(i + 1, remainingTarget - nums[i]) or canReach(i + 1, remainingTarget)
            
            memo[(i, remainingTarget)] = res

            return res
        
        return canReach(0, target)