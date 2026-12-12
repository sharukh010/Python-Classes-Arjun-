nums = [1,2,3,4,5]

# without indexes 
# for num in nums: 
#     print(num)

# for i in range(len(nums)): 
#     print(nums[i])

# for i,num in enumerate(nums): 
#     print(i,num)

# print all the elements that are in even index position 
# for i,num in enumerate(nums): 
#     if i%2 == 0: 
#         print(i,num)

# print(list(enumerate(nums)))


# write a program which prints the index of a given element in a list 
value = int(input("Number: "))
for i,num in enumerate(nums): 
    if num == value: 
        print(i)
        break 