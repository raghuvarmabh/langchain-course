from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
from tavily import TavilyClient

load_dotenv()
tavily = TavilyClient()
class Source(BaseModel):
    """Schema for the source of the information"""
    url: str = Field(dscription="The URL of the source")
class AgentResponse(BaseModel):
    """Schema for the agent response"""
    content: str = Field(description="The content of the response")
    sources: list[Source] = Field(description="The sources of the information")

@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching for {query}")
    return tavily.search(query=query)

llm = ChatOpenAI(temperature=0.5, model="gpt-5")
tools = [search]
agent = create_agent(model=llm,tools=tools,response_format=AgentResponse)
def main():
    print("test")
    agent_response = agent.invoke({"messages":[HumanMessage(content='get me weather of new york')], "agent_scratchpad":""})
    print(agent_response)
if __name__ == "__main__":
    main()