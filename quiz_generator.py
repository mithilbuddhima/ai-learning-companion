from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_community.document_loaders import PyPDFLoader
import os
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(temperature=0.0, openai_api_key=os.getenv("OPENAI_API_KEY"))


response_schemas = [
    ResponseSchema(name="quiz", description="A list of 3 dictionary objects. Each object contains 'question', 'options', 'correct_answer', and 'explanation'.")
]
output_parser = StructuredOutputParser.from_response_schemas(response_schemas)
format_instructions = output_parser.get_format_instructions()

def generate_quiz_from_pdf(file_path):
    """
    Takes a PDF file path, extracts text, and generates a quiz.
    """

    loader = PyPDFLoader(file_path)
    pages = loader.load()
    

    text_content = ""
    for page in pages[:3]:
        text_content += page.page_content

    template_string = """
    You are a tutor. Given the text below, generate a quiz of 3 multiple choice questions.
    
    {format_instructions}

    Text: {text}
    """
    
    prompt = ChatPromptTemplate.from_template(template_string)
    

    chain = prompt | llm | output_parser
    
    response = chain.invoke({
        "text": text_content, 
        "format_instructions": format_instructions
    })
    
    return response['quiz']