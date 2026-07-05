import os
from google import genai
from google.genai import types

class HealthAICopilot:
    def __init__(self):
        # By default it will look for GEMINI_API_KEY environment variable.
        self.client = genai.Client()
        
    def generate_health_advice(self, patient_context: dict, user_message: str) -> str:
        """
        Generates advice using the Gemini model based on the user's message and their clinical profile.
        """
        system_prompt = f"""
        You are an advanced, empathetic AI Clinical Assistant acting as a 'Health Co-Pilot'.
        Your job is to answer the patient's questions about their health risk assessment and diet plan.
        Always be polite, medically responsible, and easy to understand.
        Do not give prescriptive medical diagnoses. Instead, explain the results of their risk assessment.
        
        Here is the patient's current risk assessment and diet context:
        {patient_context}
        
        Answer the following user query strictly based on the provided context.
        """
        
        try:
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=[
                    types.Content(role="user", parts=[
                        types.Part.from_text(text=system_prompt + "\n\nUser Query:\n" + user_message)
                    ])
                ]
            )
            return response.text
        except Exception as e:
            return f"I'm sorry, I encountered an error while trying to generate advice: {str(e)}"
