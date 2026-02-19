from dotenv import load_dotenv
load_dotenv()

from config import setup_logging
from agents import get_supervisor_agent
from utils import clean_response

setup_logging()

if __name__ == "__main__":
    print("\n📚 Learning Support Agent 📚\n")
    print("Ask a question in any subject area, and I'll route it to the appropriate specialist.")
    print("Type 'exit' to quit.\n")

    supervisor_agent = get_supervisor_agent()

    while True:
        try:
            user_input = input("> ")
            
            if not user_input.strip():
                continue
                
            if user_input.lower() == "exit":
                print("\nGoodbye! 👋")
                break

            response = supervisor_agent(user_input)
            print(clean_response(str(response)))
            
        except KeyboardInterrupt:
            print("\n\nExecution interrupted. Exiting...")
            break
        except Exception as e:
            print(f"\nAn error occurred: {str(e)}")
            print("Please try asking a different question.")
