numberofcontacts = int(input("Enter the number of contacts to be saved:"))
contacts = {}
for i in range(numberofcontacts): 
    name = input("Enter the Name: ")
    number = input("Enter the Phone Number: ")
    if name not in contacts:
        contacts[name] = number
for key, value in contacts.items():
    print(f"{key}:{value}")

  
