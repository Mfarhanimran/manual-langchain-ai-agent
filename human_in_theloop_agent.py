from langchain_community.tools import tool
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage,AIMessage,ToolMessage
from rich import print
from tavily import TavilyClient
import os
import requests
load_dotenv()
llm = ChatMistralAI(model="mistral-large-latest")
@tool
def get_weather(city: str) -> str:
    """
    Returns the current weather of the given city.
    """
    api_key = os.getenv("OPENWEATHER_API_KEY")
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={api_key}&units=metric"
    )
    response = requests.get(url)
    if response.status_code != 200:
        return "Weather information not found."

    data = response.json()
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]
    return (
        f"Weather in {city}\n"
        f"Temperature: {temperature}°C\n"
        f"Humidity: {humidity}%\n"
        f"Condition: {description}"
    )



@tool
def latest_news(city: str) -> str:
    """
    Returns the latest news about the given city.
    """

    client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

    response = client.search(
        query=f"Latest news about {city}",
        max_results=3
    )

    news = ""

    for i, article in enumerate(response["results"], start=1):
        news += (
            f"{i}. {article['title']}\n"
            f"{article['url']}\n\n"
        )

    return news

tools = {
    "get_weather" : get_weather,
    "latest_news" : latest_news
}
message = []
llm_with_tool = llm.bind_tools([get_weather,latest_news])
print("the Ai chatboat tell about the latest neaws and currnet weather====")
# Agent loop
while True:
    query = input("entre you prompt  :: ")
    if query.lower()=="exit":
        break
    user_input = HumanMessage(content=query)
    message.append(user_input)

    result = llm_with_tool.invoke(message)
    message.append(result)

    if result.tool_calls:

        for tool_call in result.tool_calls:

            name = tool_call["name"]

            tool_result = tools[name].invoke(input=tool_call["args"])

            message.append(
                ToolMessage(
                    content=tool_result,
                    tool_call_id=tool_call["id"],
                    name = name
                )
            )
        
        final_result = llm_with_tool.invoke(message)
        message.append(final_result) 

        print(final_result.content)
        

    else:
        print(result.content)
    
    


















