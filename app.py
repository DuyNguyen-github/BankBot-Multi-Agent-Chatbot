"""BankBot Local CLI entrypoint."""
from dotenv import load_dotenv
import logging
from config.settings import settings
from agents.main_agent import MainAgent
from agents.loan_agent import LoanAgent
from rag.vector_store import VectorStore

load_dotenv()
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("bankbot")


def main():
    logger.info("Starting BankBot Local")

    # Initialize vector DB
    vs = VectorStore(path=settings.VECTOR_DB_PATH)

    # Initialize agents
    main_agent = MainAgent(vs)
    loan_agent = LoanAgent(vs)

    print("==================================")
    print("BankBot Local")
    print("==================================")

    try:
        while True:
            user = input("You:\n")
            if user.strip().lower() in {"exit", "quit"}:
                print("Goodbye")
                break

            response = main_agent.handle(user, loan_agent=loan_agent)
            print("Bot:\n", response)

    except KeyboardInterrupt:
        print("\nExiting...")


if __name__ == "__main__":
    main()
from graph.workflow import graph

query=input('> ')
print(graph.invoke({'query':query})['answer'])
