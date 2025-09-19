#%%

#Users dictionary
users = {
    id: { 
        "email": "example@address.com",
        "name": "John Doe",
        "password": "password",  
        "is_admin": False         #default is False
    }
}

#%%

#new user registration
import random

def register():
    email = str(input("Enter your email: ")).lower()
    name = str(input("Enter your full name: "))
    password = input("Enter your password: ")
    
    if '@' not in email:
        print("Invalid email format. Please try again.")
        return
    for user_id, user_info in users.items():
        if user_info["email"] == email:
            print("Email already exists. Please try again")
            return
    if len(password)<8:
        print("Failed. Password must be at least 8 characters long.")
        return
    if not any(char.isdigit()for char in password):
        print("Registration failed. Password must contain at least one digit")
        return
    
    users.update({
        random.randint(100, 999): {
            "email" : email,
            "name" : name,
            "password" : password
        }
    }
    )   
    print("Registration successful.")
#%%

#user login
def login():
    email = input("Enter your email: ")
    password = input("Enter your password: ")
    
    for user_id, user_info in users.items():
        if user_info["email"] == email and user_info["password"] == password:
            print(f"User ID: {user_id} login success!")
            return
    print("Incorrect email or password. Please try again.")
    
    
    
#%%

#Remove user by user_id
def remove_user(users, user_id):
    if user_id in users:
        del users[user_id]
        return {"Status": "Success", "message": "User removed successfully"}
    else:
        return {"Status": "Error", "message": "User not found"}

#%%

#list users
def list_users(users):
    user_list = []
    for user_id, user_info in users.items():
        user_data = {
            "id": user_id,
            "email": user_info["email"],
            "name": user_info["name"]
        }
        user_list.append(user_data)
    return user_list

#%%
#Update password

def update_password(users, user_info):
    
    