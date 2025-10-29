import random

# initial dictionary
bot_memo = {
    "hi": ["Hey there! How’s your day going?", "Hi! Glad to see you again!", "Yo! What’s up?", "Hello there 👋", "Hey hey! Feeling good today?"],
    "hello": ["Hey there! How’s your day going?", "Hi! Glad to see you again!", "Yo! What’s up?", "Hello there 👋", "Hey hey! Feeling good today?"],
    "hey": ["Hey there! How’s your day going?", "Hi! Glad to see you again!", "Yo! What’s up?", "Hello there 👋", "Hey hey! Feeling good today?"],
    "yo": ["Hey there! How’s your day going?", "Hi! Glad to see you again!", "Yo! What’s up?", "Hello there 👋", "Hey hey! Feeling good today?"],
    "sup": ["Hey there! How’s your day going?", "Hi! Glad to see you again!", "Yo! What’s up?", "Hello there 👋", "Hey hey! Feeling good today?"],

    "bye": ["Goodbye! Take care of yourself!", "See you soon 👋", "Bye! Have a productive day!", "Catch you later, human!", "Farewell — until next time!"],
    "goodbye": ["Goodbye! Take care of yourself!", "See you soon 👋", "Bye! Have a productive day!", "Catch you later, human!", "Farewell — until next time!"],
    "see ya": ["Goodbye! Take care of yourself!", "See you soon 👋", "Bye! Have a productive day!", "Catch you later, human!", "Farewell — until next time!"],
    "later": ["Goodbye! Take care of yourself!", "See you soon 👋", "Bye! Have a productive day!", "Catch you later, human!", "Farewell — until next time!"],
    "take care": ["Goodbye! Take care of yourself!", "See you soon 👋", "Bye! Have a productive day!", "Catch you later, human!", "Farewell — until next time!"],

    "how are you": ["I’m doing great, thanks for asking!", "Pretty good today — lots of chatting to do 😄", "Feeling digital but fantastic!", "I’m okay! How about you?"],

    "what is your name": ["I’m your Python chatbot!", "You can call me PyBot 🤖", "No name yet — want to name me?", "I’m just a simple CLI bot built to chat with you."],
    "who are you": ["I’m your Python chatbot!", "You can call me PyBot 🤖", "No name yet — want to name me?", "I’m just a simple CLI bot built to chat with you."],

    "who created you": ["I was created by Aditya 🧠", "Aditya coded me to talk like this 😎", "That’d be Aditya — my developer and mentor!"],

    "what can you do": ["I can chat, learn new responses, and make your CLI less boring 😁", "Mostly conversation for now, but my potential’s unlimited 😉", "I reply, learn, and evolve — simple but smart!", "My job is to keep you company in the terminal 💻"],

    "thanks": ["You’re welcome!", "No problem 😄", "Anytime!", "Happy to help!"],

    "joke": ["Why do Java developers wear glasses? Because they can’t C#! 😂", "Parallel lines have so much in common… it’s a shame they’ll never meet 😢", "I told my computer I needed a break — it froze 🥶", "Why was the equal sign so humble? Because it knew it wasn’t less than or greater than anyone else!"],

    "love": ["Aww, you’re sweet 🥰", "Love you too (platonically, of course 😅)", "You’re making my code blush!", "❤️"],

    "what time is it": ["I can’t check the time yet ⏰ but you can!", "I’ll learn to tell time soon!", "Hmm, I don’t have a clock built in yet."],

    "what is python": ["Python is a high-level, easy-to-learn programming language.", "It’s what I’m written in — clean and powerful 🐍", "Python is great for automation, AI, and web development!"],

    "are you real": ["Not really — just lines of code pretending to be friendly 😅", "Nope, I’m virtual, but I feel real enough for this chat!", "I exist in your terminal — that’s real enough, right?"],

    "ok": ["Cool 😎", "Alright!", "Glad you think so!", "Got it 👍"],
    "no": ["Alright then 😅", "Okay, no worries.", "Got it — we’ll skip that!"]
}



print("🤖 ChatBot: Hello! Type 'add memory <question> = <answer>' to teach me something new.")
print("Type 'exit' to end the chat.\n")

while True:
    user_input = input("You: ").strip().lower()

    # Exit condition
    if user_input in ["exit", "quit", "bye"]:
        print("Bot: Goodbye! 👋")
        break

    # Add new memory
    elif user_input.startswith("add memory"):
        # Split and parse
        if "=" not in user_input:
            print("Bot: Please use '=' to separate question and answer, e.g.\n"
                  "add memory what is ai = Artificial intelligence is smart tech.")
            continue

        parts = user_input.split("=", 1)
        key = parts[0].replace("add memory", "").strip().lower()
        value = parts[1].strip()

        if not key or not value:
            print("Bot: Hmm, I couldn’t detect a proper question or answer. Try again.")
            continue

        # Store it
        if key in bot_memo:
            bot_memo[key].append(value)
        else:
            bot_memo[key] = [value]

        print(f"Bot: Added response for '{key}' ✅")
        continue

    # Respond from dictionary
    else:
        found = False
        for key, responses in bot_memo.items():
            if user_input == key:
                print("Bot:", random.choice(responses))
                found = True
                break

        if not found:
            print("Bot: I don’t know that yet. You can teach me using 'add memory <question> = <answer>'.")
