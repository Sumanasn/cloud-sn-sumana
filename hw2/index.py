from flask import render_template
from flask.views import MethodView
import gbmodel

class Index(MethodView):
    def get(self):
        """
        Retrieves and displays all song entries from the database.
        """
        model = gbmodel.get_model()
        # Retrieving song data from the model and formatting it as a list of dictionaries
        entries = [
            dict(
                title=row[0], 
                genre=row[1], 
                performer=row[2], 
                writer=row[3], 
                release_date=row[4], 
                lyrics=row[5], 
                rating=row[6], 
                url=row[7]
            ) for row in model.select()
        ]
        return render_template('index.html', entries=entries)
