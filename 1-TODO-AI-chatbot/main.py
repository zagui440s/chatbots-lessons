from dotenv import load_dotenv
from openai_client import ask_chatbot

def main():
    load_dotenv()  

    print("🤖 Simple AI Chatbot")
    print("Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "quit":
            print("Goodbye! 👋")
            break

        try:
            reply = ask_chatbot(user_input)
            print("\nBot:", reply, "\n")
        except Exception as e:
            print("\n❌ Error:", e, "\n")


if __name__ == "__main__":
    main()
