from langgraph.prebuilt import create_react_agent
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_community.tools.tavily_search import TavilySearchResults


def get_response_from_ai_agent(llm_id, query, allow_search, system_prompt, provider):

    # Select LLM
    if provider == "Groq":
        llm = ChatGroq(model=llm_id)
        tools = [] 
    elif provider == "OpenAI":
        llm = ChatOpenAI(model=llm_id)
        tools = [TavilySearchResults(max_results=2)] if allow_search else []
    else:
        raise ValueError("Invalid provider")

    # Create agent
    agent = create_react_agent(
        model=llm,
        tools=tools
    )

    # Build proper message state
    state = {
        "messages": [
            SystemMessage(content=system_prompt),
            HumanMessage(content=query[0] if isinstance(query, list) else query)
        ]
    }

    response = agent.invoke(state)

    # Extract final AI response
    for msg in reversed(response["messages"]):
        if isinstance(msg, AIMessage):
            return msg.content

    return "No response generated"
