from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tool_calling_agent, AgentExecutor

# import packages for FastAPI tooling
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

# import tools
from tools import search_tool, wiki_tool, save_tool


load_dotenv()

# Test OPENAI connection:
# llm = ChatOpenAI(model="gpt-4o-mini")
# response = llm.invoke("what is the meaing of life?")
# print(response)

# Ouput structure (schema)
class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

# brain
llm = ChatOpenAI(model="gpt-4o-mini")

# enforce output strucutre (using pydantic parser).
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

# control the LLM's thought process (system behvaiour, history, chat input and agent scratchpad where the agent keeps track of tool calls)
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are a research assistant that will help generate a research paper.
            Answer the user query and use neccessary tools. 
            Wrap the output in this format and provide no other text\n{format_instructions}
            """,
        ),
        ("placeholder", "{chat_history}"),
        ("human", "{query}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
).partial(format_instructions=parser.get_format_instructions())

# --------------------------------- -------------------------------
# Initialize FastAPI application code
app = FastAPI(  # these are defaults, keep them or set explicitly
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# Allow CORS for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],  # Adjust this to your frontend's URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define the request body schema
class QueryRequest(BaseModel):
    query: str

# Define the response schema (this is a wrapper - it could be directly  defined in the post request)
class QueryResponse(BaseModel):
    response: ResearchResponse

# Define available tools to pass to the agent and agent executor
tools = [search_tool, wiki_tool, save_tool]

# Wraps the LLM, prompt, and tools into an agent object
agent = create_tool_calling_agent(
    llm=llm,
    prompt=prompt,
    tools=tools,
)

# Handles the execution of the agent
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
)

# Define the API endpoint
@app.post("/query", response_model=QueryResponse)
async def handle_query(request: QueryRequest):
    try:
        print(f"Received query: {request.query}")  # Debugging: Log the received query
        # Pass user input query into the pipeline (agent executor)
        raw_response = agent_executor.invoke({"query": request.query})

        # Parse the response
        parsed_response = parser.parse(raw_response.get("output"))
        return QueryResponse(response=parsed_response)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error: {str(e)}")
    

@app.get("/query")
def query_get():
    return {
        "message": "This endpoint only supports POST requests. Use POST with JSON: { query: ... }"
    }
    

# Run the app (if running directly)
if __name__ == "__main__":
    print("Starting FastAPI app...")
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)



# ----------------------------------------------------------------
# # NON-API WRAPPED CODE:

# # define available tools to pass tot the agent and agent executor
# tools = [search_tool, wiki_tool, save_tool]

# # wraps the llm, prompt and tools into an agent object
# agent = create_tool_calling_agent(
#     llm=llm,
#     prompt=prompt,
#     tools = tools,
# )

# # handles the execution of the agent: parse prompt, decide tool, call tool, feed result back, answer user.
# agent_exectutor = AgentExecutor(
#     agent=agent,
#     tools=tools,
#     verbose=True
# )

# # ask user to input query (not manually set)
# query = input("What can I help you research today?")

# # pass user input query into pipeline (agent exectutor)
# raw_response = agent_exectutor.invoke({"query": query})
# # print(raw_response)

# try:
# # parsed_response = parser.parse(raw_response.get("output")[0]["text"])
#     parsed_response = parser.parse(raw_response.get("output"))
#     print(parsed_response)
# except Exception as e:
#     print("Error parsing response:", e, "Raw response:", raw_response)
# ----------------------------------------------------------------