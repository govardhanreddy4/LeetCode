class Solution:
    def findGCD(self, nums: list[int]) -> int:
        big=max(nums)
        small=min(nums)

        while big%small!=0:
            temp=small
            small=big%small
            big=temp
            
        return small


                
        