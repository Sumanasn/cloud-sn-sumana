from flask.views import MethodView
from flask import request, jsonify
from ecosystem_analysis import calculate_diversity_index, calculate_risk_score
from gbmodel.model_observations import ObservationModel

obs_model = ObservationModel()

class AnalysisRoutes(MethodView):
    def get(self):
        """
        Calculate the biodiversity index for cached observations.
        Example query string: ?location=Portland
        """
        location = request.args.get("location", "Unknown Location")
        local_observations = obs_model.get_observations_by_filter(location=location)
        diversity_index = calculate_diversity_index(local_observations)
        return jsonify({"diversity_index": diversity_index})

    def post(self):
        """
        Calculate risk score for a given location based on cached data.
        Example payload: {"location": "Portland", "fragmentation": 0.3, "population_decline": 0.2}
        """
        payload = request.json
        location = payload["location"]
        fragmentation = payload["fragmentation"]
        population_decline = payload["population_decline"]

        local_observations = obs_model.get_observations_by_filter(location=location)
        diversity_index = calculate_diversity_index(local_observations)
        risk_score = calculate_risk_score(diversity_index, fragmentation, population_decline)
        return jsonify({"diversity_index": diversity_index, "risk_score": risk_score})

