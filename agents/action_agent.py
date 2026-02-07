from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from schemas import AnalysisState, ActionItem, ActionList
from typing import List
import os

def action_agent(state: AnalysisState):
    """
    Extracts actionable tasks with owners and dependencies.
    """
    document_text = state.get("document_text", "")
    
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
    
    # Use structured output for Type safety
    structured_llm = llm.with_structured_output(ActionList)

    prompt = ChatPromptTemplate.from_template(
        "You are an expert project manager. Extract all actionable tasks from the document. "
        "For each task, identify the owner, any dependencies, and the deadline if mentioned.\n\n"
        "Document:\n{document}"
    )

    chain = prompt | structured_llm
    
    try:
        result = chain.invoke({"document": document_text})
        if result and result.items:
            action_items = result.items
        else:
            action_items = []
    except Exception as e:
        print(f"Error extracting actions: {e}")
        action_items = []

    return {"action_items": action_items}
