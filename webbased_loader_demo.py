from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
llm = ChatOpenAI(model="gpt-4o", temperature=0.5)
prompt = PromptTemplate(template="What is the rice of the article in the {doc}",
                         input_variables=["doc"])
str_parser = StrOutputParser()
loader = WebBaseLoader("https://www.amazon.in/Fire-Boltt-Launched-Display-Bluetooth-Assistance/dp/B0C496V772/?_encoding=UTF8&pd_rd_w=CLJxu&content-id=amzn1.sym.fa294cf3-99e4-435e-8284-16ec3b3e2443%3Aamzn1.symc.752cde0b-d2ce-4cce-9121-769ea438869e&pf_rd_p=fa294cf3-99e4-435e-8284-16ec3b3e2443&pf_rd_r=B8JBREHKVZGC0FYA2563&pd_rd_wg=x2eDd&pd_rd_r=599b96ab-01d2-40e0-8656-aa1e718f2d8f&ref_=pd_hp_d_atf_ci_mcx_mr_ca_hp_atf_d&th=1")

doc= loader.load()

chain = prompt | llm | str_parser
print("Answer:",chain.invoke({"doc":doc[0].page_content}))