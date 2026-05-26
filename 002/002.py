# comments
# a = 5
# b = 2.0
# c = "3 "
# d = True

# result  = a + b*(int(c)**2)//(d+a % 3)
# print(type(result),result)

#2
# x = 10
# y = 3

# x+=y*2c
# print(x)
# x //=y+1
# print(x)
# x ** y-1
# print(x) # 11.0

# 3
# text = "Hello, Pythob 3.10"
# nums = [ 3, 10, 5]
# check = str(nums[0]) in text and str(nums[1]) in text or str(nums[2]) in text
# print(check) # True

# 4
# data = (True+False)*5 %3 + 0.5
# print(type(data),data)
# value = not data - 0.5 in [0,1,2]
# print(type(value),value) # False

#5  
# nums = [1, 2, 3]
# check = 2 *2 in nums +[4,5]
# print(check) #True

#6
# text = "Python"
# chars = list(text)
# print(type(chars),chars) # <class 'list'> ['P', 'y', 't', 'h', 'o', 'n']

# a = ""
# b = "False"
# c = 0   
# d = [0]

# print(bool(a), bool(b), bool(c), bool(d)) # False True False True


# text = "Marita"
# #print(text[0]) # M 
# print(text[2:4]) # ri 

#7
# nums = [1, 2, 3, 4, 5]
# result = nums[-2] *nums[2]
# print(result) # 12

#8
# info = {"a": 1, "b": 2, "c": 3}
# result = list(info.keys())[1]
# print(result) # b

#9
# data = {"x": 1,"y": 2}
# result = data["z"]
# print(result) # KeyError: 'z'

#10
# numbers = {1, 2, 3, 2, 1,4}
# result = len(numbers)+(3 in numbers)+(5 in numbers)
# print(result) # 5

#11

# a = {"val":1}
# b = a.copy()
# b["val"] = 99
# print(a["val"]) # 1    
# print(b["val"]) # 99 
from typing import List




def twoSum(self, nums: List[int], target: int) -> List[int]:            
        lastEl = 0
        idx = 0
        res = []
        if type(nums) != list or len(nums) < 1:
            return res
        for i in nums:     
         if i < target:         
           if lastEl +i == target:            
            res.append(idx-1)
            res.append(idx)
            return res
         idx+=1
         lastEl = i 
        #
        del nums[0]
        self.twoSum(self,nums,target)
       


print(twoSum(None,[3,2,3],6))        