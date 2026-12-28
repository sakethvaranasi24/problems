class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        arr = []

        for i in range(len(nums)):
            arr.append((nums[i],i))
        arr.sort()

        p1 = 0
        p2 = len(arr) - 1

        while p1 < p2:
            if arr[p1][0] + arr[p2][0] == target:
                return [arr[p1][1],arr[p2][1]]

            elif arr[p1][0] + arr[p2][0] < target:
                p1 += 1

            else:
                p2 -= 1 