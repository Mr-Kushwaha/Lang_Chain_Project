from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnableBranch, RunnablePassthrough, RunnableLambda

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.6-flash")

def word_count(text):
    return len(text.split())

temp1 = PromptTemplate(
    input_variables=["topic"],
    template="Write some important information about {topic}"
)           

parser= StrOutputParser()

info_chain = RunnableSequence(temp1, model, parser)

temp2 = PromptTemplate( 
    input_variables=["text"],
    template="Summarize the following text: {text}"
)

branch_chain = RunnableBranch(
    (lambda x: len(x.split()) > 200, RunnableSequence(temp2, model, parser)),
    RunnablePassthrough()
)

final_chain = RunnableSequence(info_chain, branch_chain)
res = final_chain.invoke({"topic": "Iran Vs Israel war"})

print(res)
