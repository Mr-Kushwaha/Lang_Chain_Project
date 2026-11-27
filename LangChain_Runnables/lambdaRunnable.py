from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableLambda

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.6-flash")

def word_count(text):
    return len(text.split())

temp = PromptTemplate(
    input_variables=["topic"],
    template="Write a joke about {topic}"
)           

parser= StrOutputParser()

joke_chain = RunnableSequence(temp, model, parser)

parallelchain = RunnableParallel({
    "joke": RunnablePassthrough(),
    "word_count": RunnableLambda(word_count)
})

final_chain = RunnableSequence(joke_chain, parallelchain)
res = final_chain.invoke({"topic": "AI"})

print(res)
