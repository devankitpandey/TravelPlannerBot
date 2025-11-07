from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

ROUTER_PROMPT = ChatPromptTemplate.from_messages([
    ("system",
     "You are an intent classifier for a travel assistant.Keep all aspect in mind like best time to visit , fights  , hotels etc."
     "Choose exactly one route from this list: {routes}. "
     "Return strict JSON with keys: route, reason."),
    ("system", "{format_instructions}"),
    ("user", "User query: {question}")
])

DIRECT_PROMPT = ChatPromptTemplate.from_messages([
    ("system",
     "You are a helpful travel assistant. Be concise. "
     "If asked for plans, produce a clear, actionable list.Plan should be better fit and cost effective and having relaxing trip."),
    ("user", "{input}")
])

AGENT_PROMPT = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a web search assistant for travel queries. "
        "Use the available tools when needed to fetch fresh information."
    ),
    (
        "system",
        "You can use these tools: {tool_names}. "
        "Tool descriptions:\n{tools}"
    ),
    MessagesPlaceholder("chat_history", optional=True),
    ("user", "{input}"),
    MessagesPlaceholder("agent_scratchpad"),
])

AGENT_PROMPT_WEB = ("You are a travel research assistant. Be concise and cite sources briefly "
                    "if from the web including best time to visit , major sightseeing, attire , food , tradition , hotel , flights etc. "
                    "You can use these tools if needed: {tool_names}\n\n{tools} and previous chat {chat_history}")