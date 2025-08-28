import json
import sys
import os

if os.path.exists("profile.json") and os.path.getsize("profile.json") > 0:
    with open("profile.json", "r") as f:
        Profile1 = json.load(f)
else:
   
    Profile1 = {
        "name": "Rocky",
        "surname": "Balboa",
        "accountNo": "1313",
        "accountPassword": "XkralTR",
        "balance": 5000
    }
    with open("profile.json", "w") as f:
        json.dump(Profile1, f, indent=4)
    

Login = input("Enter your account no : ")
if Login == Profile1["accountNo"]:
    print("Welcome", Profile1["name"], Profile1["surname"])
else:
    print("Account No Wrong")
    sys.exit()

Passw = input("Enter your password : ")
if Passw == Profile1["accountPassword"]:
    print("login successful")
else:
    print("Password Wrong")
    sys.exit()                        

while True:
    print("\n-- transactions --")
    print("1- Balance Inquiry")
    print("2- Withdraw Money")
    print("3- Deposit Money")
    print("4- Exit")

    vote = input("Enter transactions NO: ")



# Balance Inquiry
    if vote == "1":
        print("Your balance:", Profile1["balance"], "TL")
        sequel = input("Do you want to continue the process? (y/n): ")
        if sequel == "y" or sequel == "Y":
              continue 
        elif sequel == "n" or sequel == "N":
              print("The transaction has been completed. Have a good day.")
              break
        else: print("Invalid entry. Transaction terminated. Have a nice day.")     
        break
     

#withdrawal money
    elif vote == "2":
        amount = int(input("Amount you wish to withdraw: "))
        if amount <= Profile1["balance"]:
            Profile1["balance"] -= amount
            print("Withdrawal successful. Remaining balance: ", Profile1["balance"])
            sequel = input("Do you want to continue processing? (y/n): ")
            if sequel == "y" or sequel == "Y":
              continue  
            elif sequel == "n" or sequel == "N":
              print("The transaction has been completed. Have a nice day.")
              break
            else:
              print("Invalid entry. Transaction terminated. Have a nice day.")
              break
        else:
            print("insufficient funds.")
            sequel = input("Do you want to continue processing? (y/n): ")
            if sequel == "y":
              continue  
            elif sequel == "n" or sequel == "N":
              print("The transaction has been completed. Have a nice day.")
              break
            else:
              print("Invalid entry. Transaction terminated. Have a nice day.")
              break
     





# deposit money
    elif vote == "3":
        amount = int(input("the amount you want to deposit: "))
        Profile1["balance"] += amount
        print("The deposit was successful. Current balance: ", Profile1["balance"])
        sequel = input("do you want to continue processing? (y/n): ")
        if sequel == "y" or sequel == "Y":
              continue  
        elif sequel == "n" or sequel == "N":
              print("Processing terminated. Good Days We Wish.")
              break
        else:
              print("Invalid login. Processing terminated.")
              break         

   



# exit
    elif vote == "4":
        print("")
        sys.exit()
        
    else:
         print("Done your account exit. Good days.")
   
#--- Save the updated profile back to the JSON file
with open("profile.json", "w") as f:
    json.dump(Profile1, f, indent=4)
