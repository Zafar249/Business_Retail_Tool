import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from langchain_experimental.sql import SQLDatabaseChain
from langchain_huggingface import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
from langchain.prompts import SemanticSimilarityExampleSelector
from langchain.chains.sql_database.prompt import PROMPT_SUFFIX, _mysql_prompt
from langchain.prompts.prompt import PromptTemplate
from langchain.prompts import FewShotPromptTemplate
from dotenv import load_dotenv
from few_shots import few_shots

# Load the environment variables
load_dotenv()

def get_few_shots_db_chain():
    # Create an LLM object using google palm
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.1)

    # Specify the credentials of the database
    db_user = "root"
    db_password = "root"
    db_host = "localhost"
    db_name = "atliq_tshirts"

    # Form a uri using the information of the database and connet to it.
    db = SQLDatabase.from_uri(f"mysql+pymysql://{db_user}:{db_password}@{db_host}/{db_name}",
                        sample_rows_in_table_info=3)

    # Create embeddings using hugging face
    embeddings = HuggingFaceEmbeddings(model_name = "sentence-transformers/all-MiniLM-L6-v2")

    # Convert the values of each dictionary element to a single line of text
    # using space as a delimiter
    to_vectorize = [" ".join(example.values()) for example in few_shots]

    # Convert the text to a vector database using the embeddings.
    vectorstore = Chroma.from_texts(to_vectorize, embeddings, metadatas=few_shots)

    # Create a semantic similarity selector object
    example_selector = SemanticSimilarityExampleSelector(
        vectorstore=vectorstore,
        k = 2  #  Pull two similar examples from the vector database
    )

    # Create a prompt template
    example_prompt = PromptTemplate(
        input_variables=["Question","SQLQuery","SQLResult","Answer"],
        template ="\nQuestion: {Question}\nSQLQuery: {SQLQuery}\nSQLResult: {SQLResult}\nAnswer: {Answer}",
    )

    # Create a few shot template establishing a connection between llm and vector database.
    few_shot_prompt = FewShotPromptTemplate(
        example_selector=example_selector,
        example_prompt = example_prompt,
        prefix = _mysql_prompt,
        suffix = PROMPT_SUFFIX,
        input_variables = ["input", "table_info", "top_k"]
    )

    # Create a SQL database chain with the fewshot prompt template
    chain = SQLDatabaseChain.from_llm(llm, db, prompt=few_shot_prompt, return_intermediate_steps=True)
    return chain


if __name__ == "__main__":
    chain = get_few_shots_db_chain()
    answer = chain.invoke("How many total t-shirts are left in stock?")
    print(answer)