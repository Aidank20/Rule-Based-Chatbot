import random
destination={
    "Beach":['Maldives','Ibiza','Hawaii'],
    "Mountains":["Everest","Rocky","Kilimanjaro","Alps"],
    "City":["Paris","Birmingham","London","New York"]
}
greetings=["hi","hello","hey"]
def chatbot():
    print("TravelBot:Hi!I am TravelBot.Type Quit to exit.")
    while True:
        user=input("You: ").strip().lower()
        if user=='quit':
            print("TravelBot:Goodbye!")
            break
        elif any(g in user for g in greetings):
            print("TravelBot:Hello, Do you like beaches, mountains or cities?")
        elif user in destination:
            print(f"TravelBot:How about {random.choice(destination[user])}?")
        elif "recommendation" in user:
            category=random.choice(list(destination.keys()))
            print(f"TravelBot:I'd suggest {random.choice(destination[category])}{category}")
        else:
            print("TravelBot:Sorry, I did not understand that")
if __name__=="__main__":
    chatbot()
        
