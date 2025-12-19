from langchain_openai import ChatOpenAI
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferMemory
from .prompts import private_prompt

def get_chatbot():
    llm = ChatOpenAI(model="gpt-4", temperature=0.3)
    memory = ConversationBufferMemory()
    chain = LLMChain(llm=llm, prompt=private_prompt, memory=memory)
    return chain

def run_chatbot(user_input: str):
    chain = get_chatbot()
    return chain.run(user_input)