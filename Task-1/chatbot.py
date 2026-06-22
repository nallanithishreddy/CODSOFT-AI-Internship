from datetime import datetime

def show_help():
    print("\nAvailable Commands:")
    print("- hi / hello")
    print("- name")
    print("- ai")
    print("- python")
    print("- college")
    print("- courses")
    print("- placement")
    print("- internship")
    print("- time")
    print("- date")
    print("- help")
    print("- bye\n")

print("=" * 50)
print("🤖 CODSOFT AI CHATBOT")
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.")
print("=" * 50)

while True:
    user = input("\nYou: ").lower().strip()

    if user in ["hi", "hello", "hey"]:
        print("Bot: Hello! Welcome to the AI ChatBot.")

    elif "name" in user:
        print("Bot: My name is CodSoft AI ChatBot.")

    elif "ai" in user:
        print("Bot: AI stands for Artificial Intelligence.")

    elif "python" in user:
        print("Bot: Python is widely used in AI, Machine Learning, and Web Development.")

    elif "college" in user:
        print("Bot: College is a place to learn, grow, and build your career.")

    elif "courses" in user or "course" in user:
        print("Bot: Popular courses include CSE, AI & ML, Data Science, Cyber Security, and IT.")

    elif "placement" in user:
        print("Bot: Focus on DSA, Projects, Aptitude, and Communication Skills for placements.")

    elif "internship" in user:
        print("Bot: Internships help you gain practical experience and improve your resume.")

    elif "time" in user:
        current_time = datetime.now().strftime("%H:%M:%S")
        print("Bot: Current Time:", current_time)

    elif "date" in user:
        current_date = datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's Date:", current_date)

    elif "help" in user:
        show_help()

    elif "thank" in user:
        print("Bot: You're welcome. Happy to help!")

    elif user == "bye":
        print("Bot: Goodbye! Have a great day.")
        break

    else:
        print("Bot: Sorry, I don't understand that. Type 'help' to see available commands.")