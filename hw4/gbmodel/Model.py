class Model():
    def select(self):
        """
        Gets all entries from the database.
        :return: Tuple containing all rows of the database.
        """
        pass

    def insert(self, title, genre, performer, writer, release_date, lyrics, rating, url):
        """
        Inserts entry into the database.
        :param title: String
        :param genre: String
        :param performer: String
        :param writer: String
        :param release_date: String (YYYY-MM-DD format).
        :param lyrics: String
        :param rating: Integer (1-5)
        :param url: String (URL of song on a music service)
        :return: None
        :raises: Database errors on connection and insertion.
        """
        pass

