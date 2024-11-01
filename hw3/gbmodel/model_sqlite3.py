from datetime import date
from .Model import Model
import sqlite3

DB_FILE = 'songs.db'    # File for your database

class model(Model):
    def __init__(self):
        # Make sure our database exists
        connection = sqlite3.connect(DB_FILE)
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT count(rowid) FROM songs")
        except sqlite3.OperationalError:
            cursor.execute("""
                CREATE TABLE songs (
                    title TEXT, 
                    genre TEXT, 
                    performer TEXT, 
                    writer TEXT, 
                    release_date TEXT, 
                    lyrics TEXT, 
                    rating INTEGER, 
                    url TEXT
                )
            """)
        cursor.close()

    def select(self):
        """
        Gets all rows from the database.
        Each row contains: title, genre, performer, writer, release_date, lyrics, rating, url.
        :return: List of lists containing all rows from the database.
        """
        connection = sqlite3.connect(DB_FILE)
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM songs")
        result = cursor.fetchall()
        cursor.close()
        return result

    def insert(self, title, genre, performer, writer, release_date, lyrics, rating, url):
        """
        Inserts a new song entry into the database.
        :param title: String
        :param genre: String
        :param performer: String
        :param writer: String
        :param release_date: String (YYYY-MM-DD format).
        :param lyrics: String
        :param rating: Integer (1-5)
        :param url: String (URL of song on a music service)
        :return: True
        :raises: Database errors on connection and insertion.
        """
        params = {
            'title': title, 
            'genre': genre, 
            'performer': performer, 
            'writer': writer, 
            'release_date': release_date, 
            'lyrics': lyrics, 
            'rating': rating, 
            'url': url
        }
        connection = sqlite3.connect(DB_FILE)
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO songs 
            (title, genre, performer, writer, release_date, lyrics, rating, url) 
            VALUES (:title, :genre, :performer, :writer, :release_date, :lyrics, :rating, :url)
        """, params)
        connection.commit()
        cursor.close()
        return True

