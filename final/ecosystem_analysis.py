import math

def calculate_diversity_index(observations):
    species_counts = {}
    for obs in observations:
        species_name = obs.get("species_name", "Unknown Species")
        species_counts[species_name] = species_counts.get(species_name, 0) + obs.get("count", 1)

    total_count = sum(species_counts.values())
    if total_count == 0:
        return 0.0

    diversity_index = -sum(
        (count / total_count) * math.log(count / total_count) for count in species_counts.values()
    )
    return round(diversity_index, 4)

def calculate_fragmentation(observations):
    locations = {obs["location"] for obs in observations}
    return round(len(locations) / len(observations), 4)

def calculate_risk_score(diversity_index, fragmentation, population_decline):
    if diversity_index == 0:
        return 100.0
    risk_score = (fragmentation * 0.4 + population_decline * 0.4) / diversity_index
    return round(risk_score * 100, 2)

