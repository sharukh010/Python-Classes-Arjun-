# 1,2,3,4,5,6
# after spliting we will have multiple string numbers 
nums = list(map(int,input("Numbers: ").split(",")))
# 1 way 
# nums = [int(num) for num in nums]

print(f"Sum: {sum(nums)}")