class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        arr1=nums[:-1]
        arr2=nums[1:]
        if n==1:
            return nums[0]
        

        def calc(nums):
            rob1,rob2=0,0
            for n in nums:
                temp=max(rob1+n,rob2)
                rob1=rob2
                rob2=temp

            return max(rob1,rob2)

        return max(calc(arr1),calc(arr2))
