class Solution:
    def minimumPairRemoval(self, nums):
        ops = 0
        while any(nums[i] > nums[i + 1] for i in range(len(nums) - 1)):
            best, best_sum = 0, nums[0] + nums[1]
            for i in range(1, len(nums) - 1):
                if nums[i] + nums[i + 1] < best_sum:    
                    best_sum = nums[i] + nums[i + 1]
                    best = i
            nums[best:best + 2] = [best_sum]
            ops += 1
        return ops