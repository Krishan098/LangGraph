import os 
from dotenv import load_dotenv
load_dotenv()
OPENAI_API_KEY= os.getenv("OPENAI_API_KEY")
GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")
import langchain_core

from langchain.chat_models import init_chat_model

llm=init_chat_model(model="gemini-2.5-flash",model_provider="google_genai")
#print(llm.invoke("Sing a song about friends."))

from langchain_google_genai import ChatGoogleGenerativeAI

model=ChatGoogleGenerativeAI(model="gemini-2.5-flash",temperature=0)

from langchain_core.messages import HumanMessage

msg=[HumanMessage(content="Hello chatbot",name="Chiha")]
msg2=[HumanMessage(content="sing a song",name="drago")]
msg3=[HumanMessage(content="tell a motivational quote", name="raj")]
messages=[msg,msg2,msg3]

#responses=(model.batch([msg,msg2,msg3]))

# for r in responses:
#     print(r.content)

from langchain_community.tools.tavily_search import TavilySearchResults

tavily_search=TavilySearchResults(max_results=3)

search_docs=tavily_search.invoke("Find 3 active job posts and their links for the company polestar that is Driving society forward with uncompromised electric performance and progressive innovation.")

#print(search_docs)