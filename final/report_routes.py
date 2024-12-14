from flask.views import MethodView
from flask import jsonify, request
from openai_service import generate_conservation_recommendations  # Now uses Hugging Face
from ecosystem_analysis import calculate_diversity_index
from gbmodel.model_observations import ObservationModel

obs_model = ObservationModel()

class ReportRoutes(MethodView):
    def get(self):
        """
        Generate a conservation report for a given location.
        Example query string: ?location=Portland
        """
        location = request.args.get("location", "Unknown Location")
        local_observations = obs_model.get_observations_by_filter(location=location)

        diversity_index = calculate_diversity_index(local_observations)

        # Call the function to generate recommendations using Hugging Face
        recommendation = generate_conservation_recommendations(
            observations=local_observations,
            diversity_index=diversity_index,
            risk_score=0.3  # Example risk score value
        )

        return jsonify({
            "location": location,
            "diversity_index": diversity_index,
            "recommendation": recommendation
        })
