"""LeetCode practice (from python-leetcode-solutions HW4)."""

class Solution:
    def maximumProduct(self, nums):
        nums = sorted(nums)
        return max(nums[0] * nums[1] * nums[-1], nums[-1] * nums[-2] * nums[-3])

    def maximumWealth(self, accounts):
        return max(sum(row) for row in accounts)

if __name__ == "__main__":
    s = Solution()
    print("max product:", s.maximumProduct([1, 2, 3, 4]))
    print("max wealth:", s.maximumWealth([[1, 2, 3], [3, 2, 1]]))
