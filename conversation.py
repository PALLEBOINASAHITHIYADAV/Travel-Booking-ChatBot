# FSM states
START = "START"
ASK_ORIGIN = "ASK_ORIGIN"
ASK_DESTINATION = "ASK_DESTINATION"
ASK_DATE = "ASK_DATE"
CONFIRM = "CONFIRM"

state = START

origin = None
destination = None
travel_date = None

print("FSM Travel Chatbot Started")
print("Type 'exit' to quit\n")

while True:

    user = input("You: ")

    if user.lower() == "exit":
        print("Bot: Goodbye!")
        break

    # STATE 1: START
    if state == START:
        if "book" in user.lower() or "travel" in user.lower():
            state = ASK_ORIGIN
            print("Bot: Sure. Where are you travelling from?")
        else:
            print("Bot: Please tell me if you want to book a ticket.")

    # STATE 2: ASK_ORIGIN
    elif state == ASK_ORIGIN:
        origin = user.strip()
        state = ASK_DESTINATION
        print(f"Bot: Travelling from {origin}. Where are you going?")

    # STATE 3: ASK_DESTINATION
    elif state == ASK_DESTINATION:
        destination = user.strip()
        state = ASK_DATE
        print(f"Bot: Destination is {destination}. When do you want to travel?")

    # STATE 4: ASK_DATE
    elif state == ASK_DATE:
        travel_date = user.strip()
        state = CONFIRM
        print("Bot: Please confirm the details below:")
        print(f"Bot: From {origin} to {destination} on {travel_date}")
        print("Bot: Type 'yes' to confirm or 'no' to cancel.")

    # STATE 5: CONFIRM
    elif state == CONFIRM:
        if "yes" in user.lower():
            print(f"Bot: Ticket booked from {origin} to {destination} on {travel_date}.")
            print("Bot: Thank you for using our service.\n")
        else:
            print("Bot: Booking cancelled.\n")

        # RESET FSM
        state = START
        origin = None
        destination = None
        travel_date = None
