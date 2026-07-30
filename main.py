import os

from dotenv import load_dotenv

load_dotenv()  # loads all the environment variables from the .env file into the environment
print(
    os.environ.get("OPENAI_API_KEY")
)  # prints the value of the OPENAI_API_KEY environment variable
print(
    os.environ.get("OPENAI_MODEL")
)  # prints the value of the OPENAI_MODEL environment variable


def main():
    print("Hello from langchain-course!")


if __name__ == "__main__":
    main()
