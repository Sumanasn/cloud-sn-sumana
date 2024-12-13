class Model:
    def get_all_observations(self):
        """
        Retrieves all entries from the database.
        """
        raise NotImplementedError

    def get_observations_by_filter(self, **filters):
        """
        Retrieves entries filtered by given criteria.
        :param filters: Dictionary of filter criteria.
        """
        raise NotImplementedError

    def add_observation(self, species_name, location, timestamp, rarity, count, place_id):
        """
        Adds an entry to the database.
        """
        raise NotImplementedError

    def delete_observation(self, observation_id):
        """
        Deletes an entry by its ID.
        """
        raise NotImplementedError
