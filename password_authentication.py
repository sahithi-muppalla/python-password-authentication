password="25122008"
print("~~~ LOGIN SYSTEM ~~~")
for attempt in range(3):
    user_input = input("Enter Your Password: ")
    if user_input==password:
        print("Access Granted. Thank You.")
        break
    else:
        print("Wrong Password. Please Try Again.")
else:
    print("Account Blocked. Try Again After 24 Hours.")
