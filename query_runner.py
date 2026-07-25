import os
import time
import random
import dotenv
from google import genai
from google.genai.errors import APIError
dotenv.load_dotenv()
class query_runner:
    def __init__(self,temperature=0.7,model="gemini-2.5-flash"):
        self.model=model
        self.temperature=temperature
        self.client = genai.Client()

    def generate(self,prompt,max_retries=4):
        wait = 1
        for attempt in range(max_retries):
            try:
                response=self.client.models.generate_content(model=self.model,
                                                             contents=prompt,
                                                             config={'temperature':self.temperature}               
                                                                            )
                                                             return response.text               

            except APIError as e:
                pass
