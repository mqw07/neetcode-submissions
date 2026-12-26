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
        sorted_nums = sorted(nums)
        
        path = []
        res = []

        def dfs(start: int):
            cur_sum = sum(path)

            if cur_sum == target:
                res.append(path.copy())
                return

            elif cur_sum > target:
                return

            else:
                # In this case, cur_sum < target
                for i in range(start, len(nums)):
                    path.append(sorted_nums[i])
                    dfs(i)
                    path.pop()

        dfs(0)
        return res
           
