import random
from abc import ABC, abstractmethod

class Runnable(ABC):
    @abstractmethod
    def invoke(input_data):
        pass


class NakliLLM(Runnable):
    def __init__(self, model_name):
        print('LLM Called')

    def invoke(self, prompt):    #predict
        arr=['This is a nakli response from NakliLLM.', 'Delhi is the capital of India.', 'Hi, I am NakliLLM.']
        return {'response': arr[random.choice(range(len(arr)))], 'prompt': prompt}

    def generate(self, prompt):    #predict
        print('This method is going to be deprecated, please use invoke method instead')
        arr=['This is a nakli response from NakliLLM.', 'Delhi is the capital of India.', 'Hi, I am NakliLLM.']
        return {'response': arr[random.choice(range(len(arr)))], 'prompt': prompt}


class NakliPromptTemplate(Runnable):
    def __init__(self, input_variables, template):
        self.input_variables = input_variables
        self.template = template

    def invoke(self, kwargs):
        return self.template.format(**kwargs)

    def format(self, kwargs):
        print('This method is going to be deprecated, please use invoke method instead')
        return self.template.format(**kwargs)


class NakliStringOutputParser(Runnable):
    def __init__(self):
        pass

    def invoke(self, input_data):
        return str(input_data['response'])


class RunnableConnector(Runnable):
    def __init__(self, runnable_list):
        self.runnables = runnable_list

    def invoke(self, kwargs):
        result = kwargs
        for runnable in self.runnables:
            result = runnable.invoke(result)
        return result


temp1=NakliPromptTemplate(
    input_variables=["topic"],
    template="Write a joke about {topic}"
)   
temp2=NakliPromptTemplate(
    input_variables=["response"],
    template="Explain the following joke: {response}"
)
llm = NakliLLM('nakli-model')
output_parser = NakliStringOutputParser()
chain1 = RunnableConnector([temp1,llm])

chain2 = RunnableConnector([temp2,llm])
final_chain = RunnableConnector([chain1, chain2])

res=final_chain.invoke({"topic": "AI"})
print(res)


