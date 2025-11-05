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
    ("system", "You are a travel research assistant. Be concise and cite sources briefly if from the web."),
    ("system", "You can use these tools if needed: {tool_names}\n\n{tools}"),
    MessagesPlaceholder(variable_name="chat_history", optional=True),
    ("user", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])