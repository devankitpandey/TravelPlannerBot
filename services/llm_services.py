import os

from langchain.agents import create_agent

from langchain_ollama import ChatOllama
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import format_instructions, JsonOutputParser
from langgraph.constants import START, END
from langgraph.graph import StateGraph

from model.RouteDecision import RouteDecision
from model.ChatState import ChatState
from model.llm_prompts import ROUTER_PROMPT, DIRECT_PROMPT, AGENT_PROMPT, AGENT_PROMPT_WEB



# Agents
# LLM Agent
def get_llm():
    MODEL_HOST= os.getenv("MODEL_HOST")
    MODEL_NAME= os.getenv("MODEL_NAME")
    return  ChatOllama(model=MODEL_NAME,base_url=MODEL_HOST)

llm = get_llm()

# Web agent for DDG search
def get_ddf_agent():

    tool = DuckDuckGoSearchRun()
    tools = [tool]

    # AGENT_PROMPT must be the fixed ChatPromptTemplate above
    WEB_AGENT = DuckDuckGoSearchRun()
    return WEB_AGENT


ROUTES = [ "direct","web_search" ]
route_parser = JsonOutputParser(pydantic_object=RouteDecision)
# Node 1 Router node
def router_node(state:ChatState):
    ROUTE_PROMPOT = ROUTER_PROMPT.partial(routes=", ".join(ROUTES),
                                         format_instructions=route_parser.get_format_instructions())
    chain = ROUTE_PROMPOT | llm | route_parser
    raw  = chain.invoke({"question":state.input})
    route = getattr(raw,"route",raw.get("route"))
    reason = getattr(raw,"reason",raw.get("reason"))
    print(f"Route Response ::  {route} -  {reason}")
    return {"route": route, "reason": reason}

# Node 2 Adding LLM History
def load_history_node(state:ChatState):
    messages = list(state.history or [])
    messages.append(HumanMessage(content=state.input))
    return {"history":messages}

# Node 3 Direct LLM node
def direct_llm_node(state : ChatState):
    llm_chain = DIRECT_PROMPT | llm
    ai_response = llm_chain.invoke({"input":state.input})
    #print(f"LLM AI Response :: {ai_response}")
    if hasattr(ai_response,"content") :
        output = ai_response.content
    else:
        output = ai_response
    history = list(state.history or [])
    history.append(AIMessage(content=output))
    return {"history": history,"output":output}


# Node 4 Web search node

def web_search_node(state: ChatState):
    agent = get_ddf_agent()
    res = agent.invoke({
        "input": state.input,
        "chat_history": state.history,
    })

    # Normalize result:
    if isinstance(res, dict) and "output" in res:
        output = res["output"]
    else:
        output = getattr(res, "content", str(res))

    history = list(state.history or [])
    history.append(AIMessage(content=output))

    return {"history": history, "output": output}
#
# # Node 4 get weather infp
# def weather_node(state:ChatState):



#Building graph
def build_graph():
    graph = StateGraph(ChatState)
    ## Adding Nodes

    graph.add_node("router",router_node)
    graph.add_node("load_history",load_history_node)
    graph.add_node("direct",direct_llm_node)
    graph.add_node("web_search",web_search_node)
    #graph.add_node("weather",weather_node)

    # NEW: router -> load_history, then branch by route
    graph.add_edge("router", "load_history")

    def to_route(s):
        if hasattr(s, "model_dump"):
            s = s.model_dump(exclude_none=True)
        route = s.get("route")
        if not route:
            raise ValueError("No route Found ")
        return route

    graph.add_conditional_edges("load_history", to_route, {
        "direct": "direct",
        "web_search": "web_search",
    })

    # terminal edges
    for node in ["direct", "web_search"]:
        graph.add_edge(node, END)


    graph.add_edge(START,"router")
    graph.add_edge("router", "load_history")

    return graph.compile()





GRAPH = build_graph()

def call_llm_to_proccess(lc_msg_history , message) -> ChatState:
    init = ChatState(input=message,history=lc_msg_history).as_dict()
    result: ChatState = GRAPH.invoke(init)
    #print(f"Result : {result}")
    return result

