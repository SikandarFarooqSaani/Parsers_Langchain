from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel,Field

load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="conversational",
    max_new_tokens=100
)

model = ChatHuggingFace(llm=llm)

class person(BaseModel):

    name: str = Field(description='Name of the person')
    age: int=Field(gt=18, description='Age of the Person')
    city: str = Field(description=['Name of the City the person belongs to'])

parser = PydanticOutputParser(pydantic_object=person)

template = PromptTemplate(
    template='Generate the name, age and city of a fictional {place} person \n {format_instruction}',
    input_variables=['place'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)


chain = template | model | parser

final_result = chain.invoke({'Place': 'Pakistni'})
print(final_result)
""" prompt = template.invoke({'place': 'Pakistani'})
result = model.invoke(prompt)

print(prompt)

final_result = parser.parse(result.content)

print(final_result) """