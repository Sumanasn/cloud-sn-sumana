import math

def calculate_diversity_index(observations):
    """
    Calculate Shannon-Wiener Diversity Index.
    """
    species_counts = {}
    for obs in observations:
        species_counts[obs["species_name"]] = species_counts.get(obs["species_name"], 0) + obs["count"]

    total = sum(species_counts.values())
    if total == 0:
        return 0  # Avoid division by zero

    diversity_index = -sum((count / total) * math.log(count / total) for count in species_counts.values())
    return round(diversity_index, 4)

def calculate_risk_score(diversity_index, fragmentation, population_decline):
    """
    Calculate a biodiversity risk score.
    """
    fragmentation_impact = fragmentation * 0.5
    population_impact = population_decline * 0.5
    risk_score = (fragmentation_impact + population_impact) / (diversity_index or 1)
    return round(risk_score * 100, 2)

