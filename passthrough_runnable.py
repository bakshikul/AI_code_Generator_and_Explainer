from langchain_huggingface import ChatHuggingFace , HuggingFacePipeline
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel , RunnablePassthrough

llm = HuggingFacePipeline.from_model_id(
  model_id = "TinyLlama/TinyLlama-1.1B-Chat-v1.0",
  task = "text-generation",
  pipeline_kwargs = dict(
        max_new_tokens=512,
        do_sample=False,
        repetition_penalty=1.03,
    )
)
model = ChatHuggingFace(llm = llm)
parser = StrOutputParser()

code_prompt = ChatPromptTemplate.from_messages([
  ("system" , "You are a code generator"),
  ("human" , "{topic}")
])

explain_prompt = ChatPromptTemplate.from_messages([
  ("system" , "You are a helpful assistant who explains code in simple terms"),
  ("human" , "Explain this code in simple words -\n{code}")
])

chain_sequence1 = code_prompt | model | parser

chain_sequence2 = RunnableParallel({
  "code" : RunnablePassthrough(),
  "explanation" : explain_prompt | model | parser
})

chain = chain_sequence1 | chain_sequence2

result = chain.invoke({"topic" : "Write a python code to check palindrome"})

print(result['code'])
print()

print("---------------------------------------------------------------------------------------")

print()
print(result['explanation'])