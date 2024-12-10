from flask.views import MethodView
from flask import jsonify, request
from openai_service import OpenAIService
from ecosystem_analysis import calculate_diversity_index
from gbmodel.model_observations import ObservationModel

obs_model = ObservationModel()
openai_service = OpenAIService()

class ReportRoutes(MethodView):
    def get(self):
        """
        Generate a conservation report for a given location.
        Example query string: ?location=Portland
        """
        location = request.args.get("location", "Unknown Location")
        local_observations = obs_model.get_observations_by_filter(location=location)

        diversity_index = calculate_diversity_index(local_observations)
        recommendation = openai_service.generate_conservation_plan(
            diversity_index, unique_species=[obs["species_name"] for obs in local_observations]
        )

        return jsonify({"location": location, "diversity_index": diversity_index, "recommendation": recommendation})

