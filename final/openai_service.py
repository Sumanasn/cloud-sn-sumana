import os
import openai

class OpenAIService:
    def generate_conservation_plan(self, diversity_index, unique_species):
        """
        Use OpenAI to generate actionable conservation strategies.
        """
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise EnvironmentError("OPENAI_API_KEY not set")

        openai.api_key = api_key

        prompt = f"""
        Biodiversity Index: {diversity_index}
        Unique Species to Protect: {', '.join(unique_species)}

        Suggest actionable conservation strategies for this ecosystem based on the given data.
        """

        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a biodiversity expert."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=150,
                temperature=0.7
            )
            return response["choices"][0]["message"]["content"].strip()
        except openai.error.OpenAIError as e:
            print(f"Error using OpenAI API: {e}")
            return "An error occurred while generating the conservation plan."
        except Exception as e:
            print(f"Unexpected error: {e}")
            return "An unexpected error occurred."
