password = input("Enter the password: ")
count = 0
for ch in password:
    if ch.isupper():
        count += 1
    elif ch.isdigit():
        count += 1
    elif ch.islower():
        count += 1
    elif ch in "@#$%&*!?":
        count += 1
if len(password)<6:
    print("Weak password")
elif len(password) >= 8 and count == 4:
    print("Strong password")
elif len(password) >= 6 and count >= 2:
    print("Medium password")
else:
    print("Weak password")
        
  
