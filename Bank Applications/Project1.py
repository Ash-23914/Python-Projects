# users={"Ashwin":"12345","Theja":"78910","Sai":"12567","Raj":"127810"}
# def login(username,password):
#     if username in users:
#         if password == users[username]:
#             print("User Logged in Sucessfully")
#         else:
#             print("Incorrect Credentials")
#     else:
#         print("User Not Found")
# username=input()
# password=input()
# login(username = username,password = password)


# User Database
# users={username:[Password,attempst,Blocked]}
users= {"Ashwin":["12345",3,False]}
def login(username,password):
    # Checking user blocked or not
    if not users[username][2]:
        # user present in database or not
        if username in users:
            # Checking the username password
            if password==users[username]:
                print("User logged in Sucessfully")
                # updating user attempst
                users[username][1]==3
            else:
                print("Incorrect Apssword")
                # Updating user attempts
                users[username][1]-= 1
                if users[username][1]==0:
                    users[username][2]=True
                
        else:
            print("Users Not Found")