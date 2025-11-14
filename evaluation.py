def evaluate_graph(insights):
    """Evaluate clarity: entities with more connections are important."""
    sorted_entities = sorted(insights.items(), key=lambda x: x[1], reverse=True)
    score = sum(insights.values()) / len(insights) if insights else 0
    return score, sorted_entities
