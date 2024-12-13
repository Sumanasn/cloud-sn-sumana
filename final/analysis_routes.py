from flask.views import MethodView
from flask import jsonify, request, render_template
from gbmodel.model_observations import ObservationModel
from ecosystem_analysis import calculate_diversity_index, calculate_risk_score
from openai_service import generate_conservation_recommendations

obs_model = ObservationModel()

class AnalysisRoutes(MethodView):
    def get(self):
        """
        Perform biodiversity analysis for a specific place ID.
        """
        try:
            place_id = request.args.get("place_id")
            if not place_id:
                return jsonify({"error": "place_id parameter is required."}), 400

            # Fetch observations for the place ID
            observations = obs_model.get_observations_by_filter(place_id=place_id)
            if not observations:
                return jsonify({"error": "No observations found for the given place_id."}), 404

            # Extract species names and counts
            species_counts = [f"{obs['species_name']} (Count: {obs['count']})" for obs in observations]

            # Perform biodiversity analysis
            diversity_index = calculate_diversity_index(observations)
            fragmentation_score = 1.0  # Placeholder value
            risk_score = calculate_risk_score(diversity_index, fragmentation_score, population_decline=1.0)

            # Generate conservation recommendations
            recommendations = generate_conservation_recommendations(
                observations=species_counts,
                diversity_index=diversity_index,
                risk_score=risk_score,
            )

            # Render the analysis page
            return render_template(
                "analysis.html",
                place_id=place_id,
                diversity_index=diversity_index,
                fragmentation_score=fragmentation_score,
                risk_score=risk_score,
                recommendations=recommendations,
                observations=species_counts,
            )
        except Exception as e:
            print(f"Error in /analysis: {e}")
            return jsonify({"error": str(e)}), 500
