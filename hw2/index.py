from flask import render_template
from flask.views import MethodView
import gbmodel

class Index(MethodView):
    def get(self):
        """
        Serves the homepage with links to add a new song or view all songs.
        """
        return render_template('index.html')
