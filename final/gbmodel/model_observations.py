from gbmodel import get_model

class ObservationModel:
    def __init__(self):
        self.model = get_model()

    def get_all_observations(self):
        """
        Retrieve all observations from the datastore.
        """
        return self.model.get_all_observations()

    def get_observations_by_filter(self, location=None):
        """
        Retrieve observations filtered by location.
        :param location: Location to filter observations.
        """
        return self.model.get_observations_by_filter(location)

    def add_observation(self, species_name, location, timestamp, rarity, count):
        """
        Add a new observation to the datastore.
        :param species_name: Name of the species.
        :param location: Location of the observation.
        :param timestamp: Time of the observation.
        :param rarity: Rarity level of the species.
        :param count: Count of the species observed.
        """
        self.model.add_observation(species_name, location, timestamp, rarity, count)

    def add_bulk_observations(self, observations):
        """
        Add multiple observations to the datastore.
        :param observations: List of observation dictionaries.
        """
        self.model.add_bulk_observations(observations)

    def delete_observation(self, observation_id):
        """
        Delete an observation by ID.
        :param observation_id: The ID of the observation to delete.
        """
        self.model.delete_observation(observation_id)
