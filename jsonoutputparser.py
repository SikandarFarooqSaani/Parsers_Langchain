from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="conversational",
    max_new_tokens=100
)

chat = ChatHuggingFace(llm=llm)
parser = JsonOutputParser()
template1 = PromptTemplate(
    template='give me 5 facts about {topic} \n {format_instruction}',
    input_variables=['topic'], #chain.invoke needs dict
    partial_variables={'format_instruction': parser.get_format_instructions()}
)
#we send additonal instruction in template which type of output we need from llm. it gets fill before runtime
#it adds return a json object from partial_variables 
""" prompt = template1.format()

#print(prompt)

result = chat.invoke(prompt)

#print(result)

final_result = parser.parse(result.content)


print(final_result['name'])
print(type(final_result)) """

chain = template1 | chat | parser

result = chain.invoke({'topic':'Transformers'}) #chain.invoke needs dict if no input variable

print(result)

#we cannot imply schema in jsonoutputparser