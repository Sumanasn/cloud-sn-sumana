from .model_datastore import model

class ObservationModel:
    def __init__(self):
        self.datastore = model()

    def get_all_observations(self):
        return self.datastore.get_all_observations()

    def get_observations_by_filter(self, place_id):
        return self.datastore.get_observations_by_filter(place_id)

    def add_observation(self, species_name, location, timestamp, rarity, count, place_id):
        self.datastore.add_observation(species_name, location, timestamp, rarity, count, place_id)

    def add_bulk_observations(self, observations):
        self.datastore.add_bulk_observations(observations)

