def greet(name): 
    return f"Hello, {name}"

names = ["alex","bob","charlie","david"]

# without using map 
# for name in names: 
#     print(greet(name))

print(list(map(greet,names)))