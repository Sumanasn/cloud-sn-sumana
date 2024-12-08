"""
A Flask app for the Urban Wildlife & Biodiversity Monitor.
"""
import flask
import os
from controllers.observation_controller import ObservationController
from controllers.analysis_controller import AnalysisController
from controllers.report_controller import ReportController

app = flask.Flask(__name__)  # our Flask app

# Add URL rules for routes
app.add_url_rule('/observations/',
                 view_func=ObservationController.as_view('observations'),
                 methods=["GET", "POST"])

app.add_url_rule('/analysis/',
                 view_func=AnalysisController.as_view('analysis'),
                 methods=["GET", "POST"])

app.add_url_rule('/reports/',
                 view_func=ReportController.as_view('reports'),
                 methods=["GET"])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
