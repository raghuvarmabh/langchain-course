import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
load_dotenv()  # loads all the environment variables from the .env file into the environment
print(
    os.environ.get("OPENAI_API_KEY")
)  # prints the value of the OPENAI_API_KEY environment variable
print(
    os.environ.get("OPENAI_MODEL")
)  # prints the value of the OPENAI_MODEL environment variable


def main():
    print("Hello from langchain-course!")
    information = """Raghu is a great person varma is super cool honest and kind and he is a great friend to have"""
    summary_template = """
    given the information {information} about a person I want you to create:
    1. A short summary
    2. two interesting facts about them
    """
    summary_prompt_template = PromptTemplate(input_variables=["information"], template=summary_template)
# creating a model/llm instance with the temperature set to 0 and the model set to gpt-5
    llm = ChatOpenAI(temperature=0.5, model="gpt-5")
    chain = summary_prompt_template | llm
    response = chain.invoke(input={"information": information})
    print(response.content)
    print(response.content)

if __name__ == "__main__":
    main()
