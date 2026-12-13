def add_member(member: dict):
    members.append(member)

def display_member(member: dict): 
    print("="*20)
    for key in member: 
        print(f"{key.title()}: {member[key]}")
    print("="*20)

def get_member(id: int)-> dict | None: 
    for member in members: 
        if member["id"] == id: 
            return member
    return None 

def get_like_minded(id: int)-> list[dict] | None: 
    like_minded = []
    user = get_member(id)
    if user is None: 
        return None
    else: 
        for member in members: 
            if member["id"] != user["id"]: 
                if ( member["interests"].issubset(user["interests"]) or 
                     member["interests"].issuperset(user["interests"])
                   ): 
                    m = {
                        "id": member["id"],
                        "name": member["name"],
                        "interests": member["interests"],
                    }
                    like_minded.append(m)

    return like_minded if len(like_minded) > 0 else None 

options = """Options:
1. Create an Account
2. Display account details
3. Find like minded 
4. Exit"""

members = [
    {
        "id":1,
        "name":"Alex",
        "age":13,
        "dob":"01/01/2013",
        "gender": "male",
        "interests": {"cars","bikes","sports"}
    },
    {
        "id":2,
        "name":"Bob",
        "age":14,
        "dob":"01/01/2012",
        "gender": "male",
        "interests": {"cars","bikes","sports","f1","racing","adventure"}
    },
    {
        "id":3,
        "name":"Charlie",
        "age":11,
        "dob":"01/01/2015",
        "gender": "female",
        "interests": {"f1","racing","adventure"}
    },
] 
next_id = 4 

while True: 
    print(options)
    choice = int(input("Enter your choice: "))
    match choice: 
        case 1: 
            print("Create Account:")
            name = input("Name: ")
            age = int(input("Age: "))
            dob = input("DOB (DD/MM/YYYY): ")
            gender = input("Gender: ")
            interests = set(map(str.lower,input("Interests (, seperated): ").split(",")))
            member = {
                "id":next_id,
                "name":name,
                "age":age,
                "dob":dob,
                "gender":gender,
                "interests": interests
            }
            next_id += 1 
            add_member(member)
            print("Account Created...")
            print(f"Your ID: {member["id"]}")
        case 2: 
            print("Displaying Account Details:")
            member_id = int(input("ID: "))
            member = get_member(member_id)
            if member is None: 
                print("Not found..")
            else: 
                display_member(member)
        case 3: 
            print("Like Minded:")
            member_id = int(input("Your ID: "))
            like_minded = get_like_minded(member_id)
            if like_minded is None: 
                print("No match found..")
            else: 
                for member in like_minded: 
                    display_member(member)
        case 4: 
            print("Exiting..")
            break 
    print("="*20)