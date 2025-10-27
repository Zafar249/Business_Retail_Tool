from langchain_helper import get_few_shots_db_chain
import streamlit as st
import re

# Create a title for the page
st.title("Zafar T-Shirts: Database Q & A")

# Take a question as input from the user
question = st.text_input("Question: ")

if question:
    # Call the chain and get the answer
    chain = get_few_shots_db_chain()
    answer = chain.invoke(question)

    # Create a header and write the answer of the question.
    st.header("Answer")

    match = re.search(r"\d+", answer["intermediate_steps"][3])
    st.write("Answer: ", match[0])
    st.write(answer["intermediate_steps"][1])