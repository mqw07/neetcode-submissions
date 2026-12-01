class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        """
        Given distict list of integers nums, and a target integer target,
        we need to return a list of ALL unique comboes of nums 
        that add up to target

        - we can take with replacement
        - backtracking type problem

        path: [] res: []
        """
        res = []
        # [[]]

        def dfs(path, start):
            # Res stores the current candidate for a valid combo

            for i in range(start, len(nums)):
                num = nums[i]
                if sum(path) + num == target:
                    res.append(path + [num])
                elif sum(path) + num > target:
                    continue
                else:
                    dfs(path + [num], i)
        
        dfs([], 0)
        return res
                