from .Model import Model
from datetime import datetime
from google.cloud import datastore

def from_datastore(entity):
    """Translates Datastore results into the format expected by the application.

    Datastore typically returns:
        [Entity{key: (kind, id), prop: val, ...}]

    This returns:
        [title, genre, performer, writer, release_date, lyrics, rating, url]
    where all are Python strings except `rating` which is an integer.
    """
    if not entity:
        return None
    if isinstance(entity, list):
        entity = entity.pop()
    return [
        entity.get('title', ''),
        entity.get('genre', ''),
        entity.get('performer', ''),
        entity.get('writer', ''),
        entity.get('release_date', ''),
        entity.get('lyrics', ''),
        entity.get('rating', 0),
        entity.get('url', '')
    ]

class ModelDatastore:
    def __init__(self):
       
        self.client = datastore.Client('cloud-sn-sumana')

    def select(self):
        """Fetches all songs from the Datastore."""
        query = self.client.query(kind='SongEntry')
        entities = list(map(from_datastore, query.fetch()))
        return entities

    def insert(self, title, genre, performer, writer, release_date, lyrics, rating, url):
        """Inserts a new song entry into the Datastore.
        
        :param title: String
        :param genre: String
        :param performer: String
        :param writer: String
        :param release_date: String (YYYY-MM-DD format)
        :param lyrics: String
        :param rating: Integer (1-5)
        :param url: String (URL of song on a music service)
        :return: True if the insertion was successful
        """
        key = self.client.key('SongEntry')
        song_entity = datastore.Entity(key)

        # Set the properties of the entity
        song_entity.update({
            'title': title,
            'genre': genre,
            'performer': performer,
            'writer': writer,
            'release_date': release_date,
            'lyrics': lyrics,
            'rating': rating,
            'url': url,
            'created_date': datetime.now()
        })

        # Save the entity to Datastore
        self.client.put(song_entity)
        return True
