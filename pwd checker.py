import string

password =input("Enter your password: ")

upper_case = [1 if c in string.ascii_uppercase 
              else 0 for c in password ]

lower_case = [1 if c in string.ascii_lowercase 
              else 0 for c in password ]

special_chars = [1 if c in string.punctuation 
                 else 0 for c in password ]

digits = [1 if c in string.digits 
          else 0 for c in password ]

characters =[upper_case, lower_case, special_chars, digits]
length = len(password)
score = 0

# print(string.punctuation)

with open('C:\\Users\\Heni\\OneDrive\\A Yidu projects\\Pwd checker\\common-passwords.txt', 'r') as file:
    common_passwords = file.read().splitlines()


if password in common_passwords:
    print("Password is commonly used . Score: 0/10")
    exit ()



if length > 8 and all(characters):
    score +=1
  
if length >=12 and all(characters):
    score +=1
   
if length >= 16 and all(characters):
    score +=1
   
if length < 20 and all(characters):
    score +=1   
    


print(f"Password length: {str(length)} . adding {str(score)} points.")


if sum(characters[0]) > 0:
    score += 2
if sum(characters[1]) > 0:
    score += 2
if sum(characters[2]) > 0:
    score += 2
if sum(characters[3]) > 0:
    score += 2

print(f"Password has {str(sum(characters[0]))} uppercase letters, {str(sum(characters[1]))} lowercase letters, {str(sum(characters[2]))} special characters and {str(sum(characters[3]))} digits. Score: {score}/10")    

if score < 4:
    print(f"Rhe password is weak! Score: {score}/10")
elif score == 4:
    print(f"Password is moderate. Score: {score}/10")
elif score > 4 and score < 8:
    print(f"Password is strong. Score: {score}/10")
else:   
    print(f"Password is very strong! Score: {score}/10")