stored_password = "Test"; user_password = input("Enter your password: ")
stored_username = "grant"; user_username = input("Enter your username: ")
# if user_password == stored_password: 
#     if user_username == stored_username:
#        print("Access granted")
#     else:
#       print("Access denied")

if user_password == stored_password and user_username == stored_username:
    print("Access granted")
else:
    print("Access denied")