import uvicorn
from fastapi import FastAPI,Request
from src.graphs.graph_builder import GraphBuilder
from src.llms.openai_llm import OpenAILLM

import os
from dotenv import load_dotenv

load_dotenv()

app=FastAPI()

os.environ["LANGSMITH_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")

## Create APIs

@app.post("/blogs")
async def create_blogs(request:Request):
    data=await request.json()
    topic=data.get("topic","")
    language=data.get("language","")

    openai_llm=OpenAILLM()
    llm=openai_llm.get_llm()

    graph_builder=GraphBuilder(llm)

    if topic:
        graph=graph_builder.setup_graph(usecase="topic")
        state=graph.invoke(input={"topic":topic})
    elif language and topic:
        graph=graph_builder.setup_graph(usecase="topic_with_language")
        state=graph.invoke(input={"topic":topic,"current_language":language})
    
    return {"data":state}

if __name__=="__main__":
    uvicorn.run("app:app",host="0.0.0.0",port=8000,reload=True)



