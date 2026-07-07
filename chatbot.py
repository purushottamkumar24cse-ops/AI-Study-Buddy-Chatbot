#AI study buddy(rule based chat Assistant In python)
print("\nNamaste! Welcome to Our Chatbot\n")
print("You can ask me basic question.\nType'bye' to exit anytime.\n")

responses = {
    "hello": "HI, Welcome. How can is help you?",
    "how are you?": "I am very fine.Thank you",
    "who are you?": "I am smart AI chatbot",
    "motivate me": "Keep going every bug of your project makes you a better developer",
    "happy":"Great to hear that",
    "functions kya hote hai":"jakar Chapter 7 padho"
}

def getresponseofBot(userQuestion):
    userQuestion=userQuestion.lower()
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]
        
    return "Sorry i cant help you"

while True :        
    userInput = input("Please ask your question: ")
    reply = getresponseofBot(userInput)
    print("Bot reply: ",reply)

    if "bye" in userInput.lower():
        break
