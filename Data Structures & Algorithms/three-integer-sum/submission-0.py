class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Sort the array firstly
        nums.sort()
        # Declare array for final output 
        res = []

        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            l, r = i+1, len(nums) - 1

            while l <r:
                total = nums[i] + nums[l] + nums[r]

                if total == 0:
                    res.append([nums[i],nums[l],nums[r]])

                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1


                elif total < 0:
                    l += 1
                else:
                    r -= 1

        return res





        # nums.sort()
        # res = []
        # seen = set()
        # for i in range(len(nums)-2):
        #     for j in range(i+1,len(nums)):
        #         for k in range(j +1, len(nums)):
        #             if nums[i] + nums[k] + nums[j] == 0:
        #                 triplet = (nums[i],nums[j],nums[k])
        #                 if triplet not in seen:
        #                     seen.add(triplet)
        #                     res.append([nums[i],nums[j],nums[k]])
        # return res
