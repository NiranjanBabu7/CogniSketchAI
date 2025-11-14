def generate_insights(entities, relationships):
    """Simple reasoning example: count relations per entity."""
    insight = {}
    for e in entities:
        count = sum([1 for r in relationships if e in r])
        insight[e] = count
    return insight
