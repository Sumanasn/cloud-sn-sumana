"""
Datastore model implementation for Urban Wildlife & Biodiversity Monitor.
"""

from .Model import Model
from datetime import datetime
from google.cloud import datastore

def from_datastore(entity):
    """
    Translates Datastore results into the format expected by the application.

    Datastore typically returns:
        [Entity{key: (kind, id), prop: val, ...}]

    This returns:
        {
            "id": int,
            "species_name": str,
            "location": str,
            "timestamp": datetime,
            "rarity": str,
            "count": int
        }
    """
    if not entity:
        return None
    return {
        "id": entity.id,
        "species_name": entity["species_name"],
        "location": entity["location"],
        "timestamp": entity["timestamp"],
        "rarity": entity["rarity"],
        "count": entity["count"]
    }

class model(Model):
    def __init__(self):
        self.client = datastore.Client('cloud-sn-sumana')

    def select(self):
        """
        Retrieves all entries from the Datastore.
        :return: List of dictionaries with observation data.
        """
        query = self.client.query(kind='Observation')
        entities = list(map(from_datastore, query.fetch()))
        return entities

    def insert(self, species_name, location, timestamp, rarity, count):
        """
        Inserts an entry into the Datastore.
        :param species_name: String
        :param location: String
        :param timestamp: String (ISO format or datetime)
        :param rarity: String
        :param count: Integer
        :return: Boolean indicating success.
        """
        key = self.client.key('Observation')
        entity = datastore.Entity(key)
        entity.update({
            "species_name": species_name,
            "location": location,
            "timestamp": timestamp if isinstance(timestamp, datetime) else datetime.fromisoformat(timestamp),
            "rarity": rarity,
            "count": count
        })
        self.client.put(entity)
        return True

    def update(self, observation_id, data):
        """
        Updates an existing entry in the Datastore.
        :param observation_id: ID of the observation to update.
        :param data: Dictionary containing updated field values.
        :return: Boolean indicating success.
        """
        key = self.client.key('Observation', observation_id)
        entity = self.client.get(key)
        if not entity:
            return False
        entity.update(data)
        self.client.put(entity)
        return True

    def delete(self, observation_id):
        """
        Deletes an observation by its ID.
        :param observation_id: The ID of the observation to delete.
        :return: Boolean indicating success.
        """
        key = self.client.key('Observation', observation_id)
        self.client.delete(key)
        return True

    def filter_by(self, **kwargs):
        """
        Filters observations based on provided criteria.
        :param kwargs: Key-value pairs to filter by (e.g., location="Portland").
        :return: List of filtered results.
        """
        query = self.client.query(kind='Observation')
        for key, value in kwargs.items():
            query.add_filter(key, '=', value)
        entities = list(map(from_datastore, query.fetch()))
        return entities

    def count_by(self, field, value):
        """
        Counts entries matching specific criteria (e.g., count species occurrences).
        :param field: The database field to filter by (e.g., location, species_name).
        :param value: The value of the field to match.
        :return: Integer count of matching rows.
        """
        query = self.client.query(kind='Observation')
        query.add_filter(field, '=', value)
        return len(list(query.fetch()))
