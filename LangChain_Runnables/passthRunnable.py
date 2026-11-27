from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.6-flash")

temp1 = PromptTemplate(
    input_variables=["topic"],
    template="Write a joke about {topic}"
)           

temp2 = PromptTemplate( 
    input_variables=["text"],
    template="Explain the following joke: {text}"
)

parser= StrOutputParser()

parallelchain = RunnableParallel({
    "joke": RunnablePassthrough(),
    "explanation": RunnableSequence(temp2, model, parser)
})

final_chain = RunnableSequence(temp1, model, parser, parallelchain)
res = final_chain.invoke({"topic": "AI"})

print(res)
