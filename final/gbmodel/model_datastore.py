from datetime import datetime
from google.cloud import datastore

class model:
    def __init__(self):
        self.client = datastore.Client()

    def get_all_observations(self):
        query = self.client.query(kind="observations")
        return list(query.fetch())

    def get_observations_by_filter(self, location=None):
        query = self.client.query(kind="observations")
        if location:
            query.add_filter("location", "=", location)
        return list(query.fetch())

    def add_observation(self, species_name, location, timestamp, rarity, count):
        observation = datastore.Entity(self.client.key("observations"))
        observation.update({
            "species_name": species_name,
            "location": location,
            "timestamp": timestamp or datetime.now().isoformat(),
            "rarity": rarity,
            "count": count
        })
        self.client.put(observation)

    def add_bulk_observations(self, observations):
        """
        Add multiple observations to the datastore.
        :param observations: List of observation dictionaries.
        """
        entities = []
        for obs in observations:
            entity = datastore.Entity(self.client.key("observations"))
            entity.update({
                "species_name": obs.get("species_name", "Unknown"),
                "location": obs.get("location", "Unknown"),
                "timestamp": obs.get("timestamp", datetime.now().isoformat()),
                "rarity": obs.get("rarity", "common"),
                "count": obs.get("count", 1)
            })
            entities.append(entity)
        if entities:
            self.client.put_multi(entities)

    def delete_observation(self, observation_id):
        key = self.client.key("observations", observation_id)
        self.client.delete(key)
