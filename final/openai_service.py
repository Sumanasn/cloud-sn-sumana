import os
from google.cloud import aiplatform
from vertexai.generative_models import GenerativeModel
import vertexai

# Initialize Vertex AI
PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")
LOCATION = "us-central1"  # Adjust if needed

# Initialize Vertex AI
vertexai.init(project=PROJECT_ID, location=LOCATION)

def generate_conservation_recommendations(observations, diversity_index, risk_score):
    """
    Generate conservation recommendations using Vertex AI Generative Models.
    """
    observations_str = ", ".join(observations)
    prompt = (
        f"Generate actionable recommendations for biodiversity conservation based on the following details:\n"
        f"- Diversity Index: {diversity_index}\n"
        f"- Risk Score: {risk_score}\n"
        f"- Observations: {observations_str}\n\n"
        "Provide three specific and actionable recommendations for conservation efforts, highlighting the potential risks and mitigations."
    )

    try:
        # Load the Text Generation Model
        model = GenerativeModel("gemini-1.5-flash-002")
        
        # Generate the response
        generation_config = {
            "max_output_tokens": 256,
            "temperature": 0.7,
            "top_p": 0.8
        }
        
        response = model.generate_content(
            prompt,
            generation_config=generation_config
        )
        
        result = response.text.strip()
        return result
    
    except Exception as e:
        print(f"Error generating recommendations: {e}")
        return f"Error: {str(e)}"

