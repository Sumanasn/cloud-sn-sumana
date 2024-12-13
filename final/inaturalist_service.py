import requests

class INaturalistService:
    BASE_URL = "https://api.inaturalist.org/v1"

    def fetch_observations(self, place_id, limit=100):
        """
        Fetch observations from iNaturalist API for a specific place.
        """
        url = f"{self.BASE_URL}/observations"
        params = {"place_id": place_id, "per_page": limit}
        response = requests.get(url, params=params)

        if response.status_code != 200:
            print(f"Error fetching observations: {response.status_code}, {response.text}")
            return []

        data = response.json()
        observations = []
        for obs in data.get("results", []):
            observations.append({
                "species_name": obs.get("taxon", {}).get("name", "Unknown Species"),
                "location": f"{obs.get('geojson', {}).get('coordinates', ['N/A'])}",
                "timestamp": obs.get("observed_on", "N/A"),
                "rarity": obs.get("taxon", {}).get("threatened", False) and "Rare" or "Common",
                "count": obs.get("individual_count", 1),
                "place_id": obs.get("place_id", place_id),
            })

        return observations

    def search_places(self, location_name):
        """
        Search for places matching the given location name.
        """
        url = f"{self.BASE_URL}/places/autocomplete"
        params = {"q": location_name}
        response = requests.get(url, params=params)

        if response.status_code != 200:
            print(f"Error fetching places: {response.status_code}, {response.text}")
            return []

        data = response.json()
        return [
            {"id": place["id"], "name": place["display_name"]}
            for place in data.get("results", [])
        ]
