from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from schemas import AnalysisState
import os

def summary_agent(state: AnalysisState):
    """
    Generates a concise summary of the document.
    """
    document_text = state.get("document_text", "")
    
    # Initialize the LLM
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

    prompt = ChatPromptTemplate.from_template(
        "You are an expert summarizer. Analyze the following document and provide a concise summary "
        "that preserves the core intent, key constraints, and critical decisions.\n\n"
        "Document:\n{document}"
    )

    chain = prompt | llm | StrOutputParser()
    
    try:
        summary = chain.invoke({"document": document_text})
    except Exception as e:
        summary = f"Error generating summary: {str(e)}"
        
    return {"summary": summary}
