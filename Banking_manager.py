customers = [
    {"customerID": "09022001",
        "password": "bucks.4537",
        "name": "Vinod Badesha"},

    {"customerID": "24042000",
        "password": "bala@goldboy",
        "name": "Balaji Kunta"},

    {"customerID": "07122000",
        "password": "americanNational",
        "name": "Prashanth Reddy"},

    {"customerID": "11042000",
        "password": "Sankranthi2025",
        "name": "Aditya Sankranthi"},

    {"customerID": "21042000",
        "password": "KankipatiKings",
        "name": "Krishna Priya"},
]

print("----Welcome to Your Bank----")

customerID = input("Enter your customer ID: ")
password = input("Enter your password: ")
balance = 0

def checkBalance():
    print(f"Your current balance is Rs. {balance: .2f}")

def deposit():
    amount = float(input("Enter the amount you want to deposit: "))    
    balance += amount
    return balance
    

def withdraw():
    amount = float(input("Enter the amount you want to withdraw: "))
    if amount > balance:
        return "Insufficient funds."
    else:
        balance -= amount
        return balance
    
    

def logout():
    print("Logging out...")

    
def main():
    
    for customer in customers:
        balance = 0
        if str(customerID) == customer["customerID"]:
            customer_index = customers.index(customer)
    
    print("Welcome " + customers[customer_index]["name"])
    while True:
        number = int(input("\n1-Check Balance\n2-Deposit\n3-Withdraw\n4-Logout\nSelect a number for operation:"))
        if number == 1:
            checkBalance()
        elif number == 2:
            print(deposit())
            print(f"Your current balance is Rs. {balance: .2f}")
        elif number == 3:
            print(withdraw())
            print(f"Your current balance is Rs. {balance: .2f}")
        elif number == 4:
            logout()
            break


main()
    







































