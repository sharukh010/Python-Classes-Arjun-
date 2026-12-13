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

options = """Options:
1. Create an Account
2. Display account details
3. Find like minded 
4. Exit"""

members = [] 
next_id = 1 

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
        case 4: 
            print("Exiting..")
            break 
    print("="*20)