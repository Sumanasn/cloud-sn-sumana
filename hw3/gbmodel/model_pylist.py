from datetime import date
from .Model import Model

class model(Model):
    def __init__(self):
        self.songentries = []

    def select(self):
        """
        Returns songentries list of lists.
        Each list contains: title, genre, performer, writer, release_date, lyrics, rating, url.
        :return: List of lists.
        """
        return self.songentries

    def insert(self, title, genre, performer, writer, release_date, lyrics, rating, url):
        """
        Appends a new song entry into songentries.
        :param title: String
        :param genre: String
        :param performer: String
        :param writer: String
        :param release_date: String (YYYY-MM-DD format).
        :param lyrics: String
        :param rating: Integer (1-5)
        :param url: String (URL of song on a music service)
        :return: True
        """
        params = [title, genre, performer, writer, release_date, lyrics, rating, url]
        self.songentries.append(params)
        return True

