from http.cookiejar import debug

from key_value.aio.wrappers import timeout
from langchain_ollama import ChatOllama
from dotenv import load_dotenv
from langgraph.prebuilt import create_react_agent

load_dotenv()

import asyncio

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

#llm = ChatOpenAI(model="gpt-5.2")
llm = ChatOllama(
    model="qwen3.5:4b",
    base_url="http://localhost:11434",
    temperature= 0,
    debug = True,
    timeout = 120,
    num_ctx= 8192,
    num_predict= 1024

)

async def main():
    client = MultiServerMCPClient(
        {
            "internet_search":
                {
                    "transport": "stdio",
                    "command": "python",
                    "args": ["C:/Users/cxia/PycharmProjects/MCP Servers/servers/internet_search.py"]
                },
            "weather_report":
                {
                    "transport": "stdio",
                    "command": "python",
                    "args": ["C:/Users/cxia/PycharmProjects/MCP Servers/servers/weather_report.py"]

            }
        }
    )
    tools = await client.get_tools()
    agent = create_react_agent(llm,tools)

    while True:
        user_input = input("Please enter your query: ")
        try:
            inputs = {"input": user_input}
            if inputs["input"].lower() in {"exit", "quit"}:
                break
            if not inputs:
                print("Please enter your query")
                continue
            client_response = await agent.ainvoke({"inputs": user_input})
            print(client_response)
        except Exception as e:
            print(f"Error: {e}")
            break

if __name__ == "__main__":
    print("Welcome to LangChain MCP Server")
    print("-"*40)

    asyncio.run(main())
