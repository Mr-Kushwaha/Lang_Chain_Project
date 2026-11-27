import random

class NakliLLM:
    def __init__(self, model_name):
        print('LLM Called')

    def generate(self, prompt):    #predict
        arr=['This is a nakli response from NakliLLM.', 'Delhi is the capital of India.', 'Hi, I am NakliLLM.']
        return {'response': arr[random.choice(range(len(arr)))], 'prompt': prompt}


class NakliPromptTemplate:
    def __init__(self, input_variables, template):
        self.input_variables = input_variables
        self.template = template

    def format(self, kwargs):
        return self.template.format(**kwargs)


class NakliLLMChain:
    def __init__(self, llm, prompt_template):
        self.llm = llm
        self.prompt_template = prompt_template

    def run(self, kwargs):
        prompt = self.prompt_template.format(kwargs)
        return self.llm.generate(prompt)

# obj = NakliLLM('nakli-model')
# print(obj.generate('What is the capital of India?'))

temp=NakliPromptTemplate(
    input_variables=["topic", "num"],
    template="Write {num} fact about {topic}"
)   
#prompt = temp.format({"topic": "India", "num": 5})
llm = NakliLLM('nakli-model')

llm_chain = NakliLLMChain(llm, temp)

res = llm_chain.run({"topic": "India", "num": 5})
print(res)