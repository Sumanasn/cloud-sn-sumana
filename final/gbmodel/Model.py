class Model:
    def get_all_observations(self):
        """
        Retrieves all cached observations from the database.
        :return: List of observations.
        """
        raise NotImplementedError

    def get_observations_by_filter(self, **filters):
        """
        Retrieves observations filtered by criteria.
        :param filters: Dictionary of filter criteria.
        :return: List of filtered observations.
        """
        raise NotImplementedError

    def add_observation(self, species_name, location, timestamp, rarity, count):
        """
        Adds a new observation to the database.
        :param species_name: Name of the species.
        :param location: Location of the observation.
        :param timestamp: Time of the observation.
        :param rarity: Rarity level of the species.
        :param count: Number of individuals observed.
        :return: None
        """
        raise NotImplementedError

    def delete_observation(self, observation_id):
        """
        Deletes an observation by its ID.
        :param observation_id: ID of the observation to delete.
        :return: None
        """
        raise NotImplementedError

