import io
import os

from dotenv import load_dotenv
from google import genai
from gtts import gTTS

# load the environment variable
load_dotenv()
my_api_key = os.getenv('GEMINI_API_KEY')


#initialized client
client = client = genai.Client(api_key = my_api_key)


#note generator

def note_generator(images):
    
    prompt = '''
    you need to give me summery note of the images in 100 words . make sure to add necessary markdown to differentiate different sections'''

    response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[images,prompt],)

    return response.text

def audio_transcription(text):
    speech = gTTS(text,lang='en',slow=False)

    audio_buffer = io.BytesIO()

    speech.write_to_fp(audio_buffer)

    return audio_buffer

def quiz_generator(images,difficulty):
    prompt = f'''
    you need to give me 10 quizzes based on the images and set difficulty level {difficulty} , with 3 options(a,b,c), also give answers. make sure to add necessary markdown to differentiate different sections'''

    response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents=[images,prompt],)

    return response.text