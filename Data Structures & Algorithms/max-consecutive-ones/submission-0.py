class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
      max_n = 0
      n = 0
      for i in nums:
        if i == 1:
            n += 1
            max_n = max(n,max_n)
        else:
            n = 0
      return max_n

        