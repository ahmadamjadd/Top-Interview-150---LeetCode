class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        candidates.sort()

        def backtrack(index: int, path: List[int], current_sum: int):
            if current_sum == target:
                ans.append(path.copy())
                return
            if current_sum > target:
                return

            for i in range(index, len(candidates)):
                if i > index and candidates[i] == candidates[i - 1]:
                    continue

                path.append(candidates[i])
                backtrack(i + 1, path, current_sum + candidates[i])
                path.pop()

        backtrack(0, [], 0)
        return ans
