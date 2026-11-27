from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.6-flash")

temp1 = PromptTemplate(
    input_variables=["topic"],
    template="Generate the tweet about {topic}"
)           

temp2 = PromptTemplate( 
    input_variables=["topic"],
    template="Generate the LinkedIn post about: {topic}"
)

parser= StrOutputParser()

parallelchain = RunnableParallel({
    "tweet": RunnableSequence(temp1, model, parser),
    "linkedin": RunnableSequence(temp2, model, parser)
})
res = parallelchain.invoke({"topic": "LayOffs in Tech Industry"})

print(res)
