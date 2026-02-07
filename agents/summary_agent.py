# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from schemas import AnalysisState
# import os

# def summary_agent(state: AnalysisState):
#     """
#     Generates a concise summary of the document.
#     """
#     document_text = state.get("document_text", "")
    
#     # Initialize the LLM
#     llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

#     prompt = ChatPromptTemplate.from_template(
#         "You are an expert summarizer. Analyze the following document and provide a concise summary "
#         "that preserves the core intent, key constraints, and critical decisions.\n\n"
#         "Document:\n{document}"
#     )

#     chain = prompt | llm | StrOutputParser()
    
#     try:
#         summary = chain.invoke({"document": document_text})
#     except Exception as e:
#         summary = f"Error generating summary: {str(e)}"
        
#     return {"summary": summary}

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_text_splitters import RecursiveCharacterTextSplitter
from schemas import AnalysisState

def summary_agent(state: AnalysisState):
    """
    Context-aware rolling summary agent.
    Refines the summary using previous summary + current chunk.
    """
    document_text = state.get("document_text", "")

    # 1. Split document into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1500,
        chunk_overlap=250,
        separators=["\n\n", "\n", ".", " ", ""],
    )
    chunks = splitter.split_text(document_text)

    # 2. Initialize LLM
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0
    )

    # 3. REFINEMENT prompt (KEY CHANGE)
    prompt = ChatPromptTemplate.from_template(
        """
You are an expert summarizer refining a summary of a LONG document.

You are given:
1. A summary of the document so far
2. The next section of the document

Your task:
- Re-write the summary so it accurately reflects BOTH inputs as a single document
- You MAY rephrase, compress, merge, or remove earlier points if they are less important
- Merge overlapping ideas
- Preserve critical intent, constraints, and decisions
- Keep the summary concise and coherent

IMPORTANT:
- Return a NEWLY WRITTEN summary
- Do NOT append or list sections
- Do NOT keep wording just because it appeared earlier

Previous Summary:
{previous_summary}

New Document Section:
{current_chunk}
"""
    )

    chain = prompt | llm | StrOutputParser()

    # 4. Rolling refinement loop
    rolling_summary = ""

    for chunk in chunks:
        try:
            rolling_summary = chain.invoke({
                "previous_summary": rolling_summary,
                "current_chunk": chunk
            })
        except Exception as e:
            rolling_summary = f"Error generating summary: {str(e)}"
            break

    # 5. Update ONLY the summary field
    return {"summary": rolling_summary}