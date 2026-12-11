class Solution:
    def containsDuplicates(self,nums : list[int])-> bool :
        hashset = set()
        
        for n in nums:
            if n in hashset:
                return True
            hashset.add(n)
        return False



S = Solution()
nums = []
itr = int(input("Eneter the number of element you want to enter:"))

for i in range(itr):
    s = int(input('Enter the element :'))
    nums.append(s)
    
    
is_duplicate = S.containsDuplicates(nums)
print(is_duplicate)