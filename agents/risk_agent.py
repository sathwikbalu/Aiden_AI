from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from schemas import AnalysisState, RiskItem, RiskList
from typing import List
import os

def risk_agent(state: AnalysisState):
    """
    Identifies risks and open issues.
    """
    document_text = state.get("document_text", "")
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
    
    # Use structured output for Type safety
    structured_llm = llm.with_structured_output(RiskList)

    prompt = ChatPromptTemplate.from_template(
        "You are an expert risk analyst. Identify all unresolved questions, missing data, "
        "assumptions, and potential risks implied by the document.\n\n"
        "Document:\n{document}"
    )

    chain = prompt | structured_llm
    
    try:
        result = chain.invoke({"document": document_text})
        if result and result.items:
            risks = result.items
        else:
            risks = []
    except Exception as e:
        print(f"Error extracting risks: {e}")
        risks = []

    return {"risks": risks}
