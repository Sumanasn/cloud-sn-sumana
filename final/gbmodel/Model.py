class Model:
    def select(self):
        """
        Gets all entries from the database.
        :return: List of dictionaries containing all rows of the database.
        """
        raise NotImplementedError

    def insert(self, species_name, location, timestamp, rarity, count):
        """
        Inserts an entry into the database.
        :param species_name: String
        :param location: String
        :param timestamp: String
        :param rarity: String
        :param count: Integer
        :return: None
        :raises: Database errors on connection and insertion.
        """
        raise NotImplementedError

    def update(self, observation_id, data):
        """
        Updates an existing entry in the database.
        :param observation_id: ID of the observation to update.
        :param data: Dictionary containing updated field values.
        :return: None
        :raises: Database errors on connection and update.
        """
        raise NotImplementedError

    def delete(self, observation_id):
        """
        Deletes an entry from the database.
        :param observation_id: ID of the observation to delete.
        :return: None
        :raises: Database errors on connection and deletion.
        """
        raise NotImplementedError

    def filter_by(self, **kwargs):
        """
        Filters entries based on given criteria (e.g., location, species_name).
        :param kwargs: Key-value pairs for filtering criteria.
        :return: List of dictionaries containing filtered rows.
        :raises: Database errors on connection and query.
        """
        raise NotImplementedError

    def count_by(self, field, value):
        """
        Counts entries matching specific criteria (e.g., count species occurrences).
        :param field: The database field to filter by (e.g., location, species_name).
        :param value: The value of the field to match.
        :return: Integer count of matching rows.
        """
        raise NotImplementedError
