from flask.views import MethodView
from flask import render_template, request, jsonify
from inaturalist_service import INaturalistService
from gbmodel.model_observations import ObservationModel

# Initialize services
inat_service = INaturalistService()
obs_model = ObservationModel()

class ObservationRoutes(MethodView):
    def get(self):
        """
        Render the observations page with places or fetched observations.
        """
        try:
            place_id = request.args.get("place_id")
            location = request.args.get("location")

            # Fetch observations for a specific place_id
            if place_id:
                observations = obs_model.get_observations_by_filter(place_id=place_id)
                print(f"Fetched observations for place_id {place_id}: {observations}")
                return render_template("observations.html", observations=observations)

            # Search for matching places based on location
            if location:
                places = inat_service.search_places(location)
                print(f"Places matching location '{location}': {places}")
                return render_template("observations.html", places=places)

            # Default: Render the page with no data
            return render_template("observations.html")
        except Exception as e:
            print("Error in GET /observations:", e)
            return jsonify({"error": str(e)}), 500

    def post(self):
        """
        Add observations for a specific place ID.
        """
        try:
            data = request.get_json()
            if not data or "place_id" not in data:
                return jsonify({"error": "place_id is required"}), 400

            place_id = data["place_id"]
            print(f"POST request received for place_id: {place_id}")

            # Fetch observations from the iNaturalist API
            observations = inat_service.fetch_observations(place_id=place_id)
            print(f"Fetched {len(observations)} observations for place_id {place_id}")

            # Add observations to the database
            obs_model.add_bulk_observations(observations)
            print(f"Added {len(observations)} observations to datastore")

            return jsonify({"success": True, "fetched_observations": len(observations)})
        except Exception as e:
            print("Error in POST /observations:", e)
            return jsonify({"error": str(e)}), 500

