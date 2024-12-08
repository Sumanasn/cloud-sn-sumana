from gbmodel import get_model
from datetime import datetime

class ObservationModel:
    def __init__(self):
        # Fetch the configured database model (datastore, sqlite3, etc.)
        self.db_model = get_model()

    def add_observation(self, species_name, location, timestamp, rarity, count):
        """
        Adds a new observation to the database.
        :param species_name: String
        :param location: String
        :param timestamp: String (ISO format) or datetime object
        :param rarity: String (e.g., 'common', 'rare')
        :param count: Integer (number of individuals observed)
        :return: Boolean indicating success
        """
        # Ensure timestamp is in datetime format
        if not isinstance(timestamp, datetime):
            timestamp = datetime.fromisoformat(timestamp)

        # Delegate the insert to the database model
        return self.db_model.insert(species_name, location, timestamp, rarity, count)

    def get_all_observations(self):
        """
        Retrieves all observations from the database.
        :return: List of dictionaries containing all observations.
        """
        return self.db_model.select()

    def get_observations_by_filter(self, **filters):
        """
        Retrieves observations filtered by specific criteria.
        :param filters: Key-value pairs for filtering (e.g., location='Portland')
        :return: List of filtered observations.
        """
        return self.db_model.filter_by(**filters)

    def update_observation(self, observation_id, data):
        """
        Updates an observation in the database.
        :param observation_id: The ID of the observation to update.
        :param data: Dictionary containing updated values.
        :return: Boolean indicating success.
        """
        return self.db_model.update(observation_id, data)

    def delete_observation(self, observation_id):
        """
        Deletes an observation by its ID.
        :param observation_id: The ID of the observation to delete.
        :return: Boolean indicating success.
        """
        return self.db_model.delete(observation_id)

    def count_observations(self, field, value):
        """
        Counts the number of observations matching specific criteria.
        :param field: Field name (e.g., 'rarity').
        :param value: Field value to match (e.g., 'rare').
        :return: Integer count of matching observations.
        """
        return self.db_model.count_by(field, value)
