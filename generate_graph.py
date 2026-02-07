from graph import create_graph
import asyncio

def generate_graph_image():
    try:
        graph = create_graph()
        # Get the graph as a mermaid PNG
        png_data = graph.get_graph().draw_mermaid_png()
        
        output_path = "graph_flow.png"
        with open(output_path, "wb") as f:
            f.write(png_data)
        
        print(f"Graph image saved to {output_path}")
    except Exception as e:
        print(f"Error generating graph image: {e}")
        # fallback to printing mermaid text if image generation fails (requires external tools sometimes)
        try:
            print("Mermaid definition:")
            print(graph.get_graph().draw_mermaid())
        except:
            pass

if __name__ == "__main__":
    generate_graph_image()
