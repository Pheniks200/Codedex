from dotenv import load_dotenv
from google.genai import types
from google import genai

load_dotenv()  
client = genai.Client()

def generate_blog(paragraph_topic: str) -> str:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Write a paragraph about the following topic: {paragraph_topic}",
        config=types.GenerateContentConfig(
            max_output_tokens=400,
            temperature=0.3,
        ),
    )
    return response.text

keep_writing = True

while keep_writing:
  answer = input('Write a paragraph? Y for yes, anything else for no. ')
  if (answer == 'Y'):
    paragraph_topic = input('What should this paragraph talk about? ')
    print(generate_blog(paragraph_topic))
  else:
    keep_writing = False