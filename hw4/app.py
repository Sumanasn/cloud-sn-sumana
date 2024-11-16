"""
A simple song submission flask app.
"""
import flask
from flask.views import MethodView
from index import Index
from sign import Sign
from all_songs import AllSongs

app = flask.Flask(__name__)  # Initialize our Flask app

# Define the URL route for the index page (song listing)
app.add_url_rule('/',
                 view_func=Index.as_view('index'),
                 methods=["GET"])

# Define the URL route for viewing all songs
app.add_url_rule('/all_songs',
                 view_func=AllSongs.as_view('all_songs'),
                 methods=["GET"])

# Define the URL route for submitting a new song
app.add_url_rule('/sign',
                 view_func=Sign.as_view('sign'),
                 methods=['GET', 'POST'])

if __name__ == '__main__':
    # Run the app in debug mode, listening on port 5000
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT',5000)))

