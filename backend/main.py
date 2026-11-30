from ai import ask_baymax

while True:
    user_message = input("user: ")
    reply = ask_baymax(user_message)

    if user_message.lower()=="exit":
        print("Baymax: Goodbye!")
        break
    print("Baymax:", reply)
