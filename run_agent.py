from chat_router import chat_handler
import logging

logging.basicConfig(
    filename="answer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s\n%(message)s\n"
)

def main():
    session_id = "default"

    while True:
        user_input = input(f"[{session_id}] You: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("Exited")
            break

        if user_input.startswith("/session"):
            parts = user_input.split()
            if len(parts) == 2:
                session_id = parts[1]
                print(f"Switched to session '{session_id}'\n")
            else:
                print("Usage: /session <session_id>\n")
            continue

        response = chat_handler(session_id, user_input)

        logging.info(
            f"user input: {user_input}\n"
            f"response:\n{response}\n"
            f"{'-'*20}"
        )
        if "answer" in response:
            print(f"Agent: {response['answer']}")
        else:
            print(f"Agent: {response}")

if __name__ == "__main__":
    main()
