from google.cloud import datastore
from datetime import datetime

class model:
    def __init__(self):
        self.client = datastore.Client('cloud-sn-sumana')

    def get_all_observations(self):
        query = self.client.query(kind="observations")
        return list(query.fetch())

    def get_observations_by_filter(self, place_id):
        query = self.client.query(kind="observations")
        query.add_filter("place_id", "=", place_id)
        return list(query.fetch())

    def add_observation(self, species_name, location, timestamp, rarity, count, place_id):
        key = self.client.key("observations")
        entity = datastore.Entity(key=key)
        entity.update({
            "species_name": species_name,
            "location": location,
            "timestamp": timestamp or datetime.now().isoformat(),
            "rarity": rarity,
            "count": count,
            "place_id": place_id
        })
        self.client.put(entity)
        print("observation successfully added")

    def add_bulk_observations(self, observations):
        entities = []
        for obs in observations:
            key = self.client.key("observations")
            entity = datastore.Entity(key=key)
            entity.update(obs)
            entities.append(entity)
        if entities:
            self.client.put_multi(entities)
            print("success")

    def delete_observation(self, observation_id):
        key = self.client.key("observations", observation_id)
        self.client.delete(key)

