SUBJECTS = ("Math","English","Chemistry","Physics","Computer Science")
# 1. Math 
# for i in range(len(SUBJECTS)): 
#     print(f"{i+1}. {SUBJECTS[i]}")

# print(list(enumerate(SUBJECTS)))

for i,subject in enumerate(SUBJECTS): 
    print(f"{i+1}. {subject}")