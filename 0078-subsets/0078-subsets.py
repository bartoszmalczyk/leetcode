class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = []
        n = len(nums)
        def backtracking(stage, curr):
            nonlocal n
            if stage >= n:
                ans.append(curr[:])
                return 
            curr.append(nums[stage])
            backtracking(stage + 1, curr)
            curr.pop()
            backtracking(stage + 1, curr)
        backtracking(0,[])
        return ans
