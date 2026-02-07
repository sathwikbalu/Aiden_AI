import os
import sys
from dotenv import load_dotenv
from graph import create_graph
# import langchain to suppress debug logs if needed, or configure logging
import logging

# Load environment variables
load_dotenv()

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <document_path>")
        sys.exit(1)

    doc_path = sys.argv[1]
    
    if not os.path.exists(doc_path):
        print(f"Error: File not found at {doc_path}")
        sys.exit(1)

    try:
        with open(doc_path, "r", encoding="utf-8") as f:
            text = f.read()
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

    # print("Initialize Graph...")
    graph = create_graph()
    
    initial_state = {"document_text": text}
    
    print("Running Agents (this may take a moment)...")
    try:
        result = graph.invoke(initial_state)
        
        print("\n=== SUMMARY ===")
        print(result.get("summary", "No summary generated."))
        
        print("\n=== ACTION ITEMS ===")
        actions = result.get("action_items", [])
        if not actions:
            print("No action items found.")
        else:
            for i, action in enumerate(actions, 1):
                # Handle Pydantic objects safely
                task = getattr(action, 'task', str(action))
                owner = getattr(action, 'owner', 'Unknown')
                dep = getattr(action, 'dependency', 'None')
                print(f"{i}. {task} (Owner: {owner}) [Dependency: {dep}]")
        
        print("\n=== RISKS & OPEN ISSUES ===")
        risks = result.get("risks", [])
        if not risks:
            print("No risks identified.")
        else:
            for i, risk in enumerate(risks, 1):
                risk_desc = getattr(risk, 'risk', str(risk))
                impact = getattr(risk, 'impact', 'Unknown')
                print(f"{i}. {risk_desc} (Impact: {impact})")
                
    except Exception as e:
        print(f"Error running graph: {e}")
        # print full stack trace for debugging
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
