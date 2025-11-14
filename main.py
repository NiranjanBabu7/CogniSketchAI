# main.py

import nltk

# Ensure required NLTK resources are downloaded
nltk.download('punkt_tab')
nltk.download('stopwords')

from utils.text_parser import extract_entities, extract_relationships
from utils.graph_builder import build_graph, visualize_graph
from utils.reasoning import generate_insights
from utils.evaluation import evaluate_graph

def main():
    # Example input
    with open("data/example_input.txt", "r") as f:
        text = f.read()

    # Step 1: Extract entities
    entities = extract_entities(text)
    print(f"Entities: {entities}")

    # Step 2: Extract relationships
    relationships = extract_relationships(entities)
    print(f"Relationships: {relationships}")

    # Step 3: Build & visualize graph
    G = build_graph(entities, relationships)
    graph_path = visualize_graph(G)
    print(f"Graph saved to: {graph_path}")

    # Step 4: Generate insights
    insights = generate_insights(entities, relationships)
    print(f"Insights: {insights}")

    # Step 5: Evaluate graph
    score, ranked_entities = evaluate_graph(insights)
    print(f"Graph Evaluation Score: {score}")
    print(f"Ranked Entities: {ranked_entities}")

if __name__ == "__main__":
    main()
