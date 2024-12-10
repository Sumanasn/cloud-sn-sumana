"""
A Flask app for the Urban Wildlife & Biodiversity Monitor.
"""
import flask
import os
from observation_routes import ObservationRoutes
from analysis_routes import AnalysisRoutes
from report_routes import ReportRoutes

app = flask.Flask(__name__)

# Add URL rules for routes
app.add_url_rule('/observations/',
                 view_func=ObservationRoutes.as_view('observations'),
                 methods=["GET", "POST"])

app.add_url_rule('/analysis/',
                 view_func=AnalysisRoutes.as_view('analysis'),
                 methods=["GET", "POST"])

app.add_url_rule('/reports/',
                 view_func=ReportRoutes.as_view('reports'),
                 methods=["GET"])

@app.route('/')
def index():
    """
    Root route that redirects to /observations/ or displays a welcome page.
    """
    # Uncomment one of the following options:

    # Option 1: Redirect to /observations/
    # return flask.redirect(flask.url_for('observations'))

    # Option 2: Render a welcome page
    return flask.render_template('index.html')


# Debugging: Print all registered routes
print("Registered routes:")
for rule in app.url_map.iter_rules():
    print(f"{rule.endpoint}: {rule}")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=True)
