class Solution:
    def permute(self, nums):
        result = []
        used = [False] * len(nums)

        def explore(current):
            if len(current) == len(nums):
                result.append(current[:])
                return

            for i in range(len(nums)):
                if used[i]:
                    continue

                used[i] = True
                current.append(nums[i])

                explore(current)

                current.pop()
                used[i] = False

        explore([])
        return result
        