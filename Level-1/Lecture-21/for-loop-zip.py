names = ["alex","bob","charlie","david"]
dobs = ["11/12/2004","12/10/2004","13/02/2004","01/12/2004"]
genders = ["male","male","female","male"]

length = len(names)

# for i in range(length): 
#     print(f"Name: {names[i]}, DOB: {dobs[i]}")

# for name,dob,gender in zip(names,dobs,genders): 
#     print(f"Name: {name}, DOB: {dob}, Gender: {gender}")

print(list(zip(names,dobs,genders)))