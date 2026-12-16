nums = [25, 45,78,90]
print(nums[3])
print(nums[2:])
print(nums[-1])
names = ["shubham","shikha","amit"]
values = ["Shubham", 25, 2.3]

mil = [nums,names]
print(mil)

nums.append(45)
print(nums)
nums.insert(2,77)
print(nums)
nums.remove(45)
print(nums)
print(nums.pop(3))
print(nums.pop())
print(nums)
del nums[1:]
nums.extend([29,12,30,32])

len(nums)
min(nums)
max(nums)
sum(nums)
nums.sort()