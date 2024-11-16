from flask import redirect, request, url_for, render_template
from flask.views import MethodView
import gbmodel

class Sign(MethodView):
    def get(self):
        """
        Renders the form to submit a new song.
        """
        return render_template('sign.html')

    def post(self):
        """
        Accepts POST requests to submit a new song entry;
        Redirect to the index page when the submission is completed.
        """
        model = gbmodel.get_model()
        # Collecting form data for the song entry
        title = request.form['title']
        genre = request.form['genre']
        performer = request.form['performer']
        writer = request.form['writer']
        release_date = request.form['release_date']
        lyrics = request.form['lyrics']
        rating = request.form['rating']
        url = request.form['url']

        # Inserting the collected data into the model (database)
        model.insert(title, genre, performer, writer, release_date, lyrics, rating, url)

        # Redirect to the index page after the song is added
        return redirect(url_for('index'))
