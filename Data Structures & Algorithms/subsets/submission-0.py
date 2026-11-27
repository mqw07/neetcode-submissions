class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        """
        We're given a set of numbers, we want to return EVERY possible subset
        of the the set.

        - the set contains between 1 and 10 UNiQUE integers
        
        """
        path = []
        sets = []

        def dfs(start):
            # Need to save every node
            sets.append(path.copy())
            for i in range(start, len(nums)):
                path.append(nums[i])
                dfs(i + 1)
                path.pop()

        dfs(0)
        
        return sets