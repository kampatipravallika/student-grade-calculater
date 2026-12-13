text = input("Enter the text: ")
vowels = 0
consonants = 0
digits = 0
spaces = 0
specialCharacters = 0
for ch in text:
    if ch in "AEIOUaeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1
    elif ch == " ":
        spaces += 1
    else:
        specialCharacters += 1
        
print("Total Charecters: ",len(text))
print("Vowels: ",vowels)
print("Consonants: ",consonants)
print("Spaces: ",spaces)
print("Digits: ",digits)
print("Special Characters: ",specialCharacters)       
    
        
