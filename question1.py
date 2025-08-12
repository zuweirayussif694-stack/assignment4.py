userWord = ""
index = 0
userWord = input("enter a word: ")
while index < len(userWord):
    print(userWord[index])
    index += 1

# Declaring variables
correctPassword = "secret"
userAttempt = ""
attemptsLeft = 3

# While loop for password attempts
while attemptsLeft > 0 and userAttempt != correctPassword:
    userAttempt = input("Enter password (Attempts left: " + str(attemptsLeft) + "): ")
    attemptsLeft -= 1

#Checking result after loop ends
if userAttempt == correctPassword:
    print("Access Granted!")
else:
    print("Access Denied!")
