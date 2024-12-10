from flask.views import MethodView
from flask import jsonify, request, render_template
from inaturalist_service import INaturalistService
from gbmodel.model_observations import ObservationModel

# Initialize models and services
obs_model = ObservationModel()
inat_service = INaturalistService()


class ObservationRoutes(MethodView):
    def get(self):
        """
        Render the observations page.
        """
        try:
            # Check if a specific place_id is provided
            if request.args.get("place_id"):
                place_id = request.args.get("place_id")
                # Fetch observations for the specific place_id
                observations = inat_service.fetch_observations(place_id=place_id, limit=20)
                return render_template("observations.html", observations=observations)

            # If a location is provided, search for matching places
            location = request.args.get("location")
            if location:
                places = inat_service.search_places(location)
                return render_template("observations.html", places=places, location=location)

            # Default: Render the search form
            return render_template("observations.html")
        except Exception as e:
            print("Error in GET /observations:", e)
            return jsonify({"error": str(e)}), 500

    def post(self):
        """
        Add new observations by fetching data from the iNaturalist API.
        The request should include a valid `place_id` in the JSON payload.
        Example JSON payload:
        {
            "place_id": 123456
        }
        """
        try:
            # Parse the JSON payload for place_id
            place_id = request.json.get("place_id")
            if not place_id:
                return jsonify({"error": "place_id is required"}), 400

            # Fetch observations from iNaturalist API
            observations = inat_service.fetch_observations(place_id=place_id)

            # Add each fetched observation to the database
            for obs in observations:
                obs_model.add_observation(
                    species_name=obs["species_name"],
                    location=obs["location"],
                    timestamp=obs["timestamp"],
                    rarity=obs["rarity"],
                    count=obs["count"],
                )

            return jsonify({"success": True, "fetched_observations": len(observations)})
        except Exception as e:
            print("Error in POST /observations:", e)
            return jsonify({"error": str(e)}), 500
