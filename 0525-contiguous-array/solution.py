class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        hashmap={0:-1}
        sum=0
        MaxLength=0
        for i in range (len(nums)):
            if nums[i]==0:
                sum-=1
            else:
                sum+=1
            if sum in hashmap:
                length=i-hashmap[sum]
                MaxLength=max(MaxLength,length)
            else:
                hashmap[sum]=i
        return MaxLength      
