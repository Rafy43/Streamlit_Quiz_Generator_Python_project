from google import genai
from dotenv import load_dotenv
import os
from gtts import gTTS
import io

from streamlit import image, text

#loading the environment variable
load_dotenv()

my_api_key = os.getenv("GEMINI_API_KEY")

#initializing a client
client = genai.Client(api_key= my_api_key)


#note generator
def note_generator(images):
    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[images,"Summarize the picture in note format at max 100 words in bangla language,use bullet points and subheadings if necessary"]
    )
    return response.text

def audio_transcription(text):

    speech = gTTS(text,lang='bn',slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer


def quiz_generator(image,difficulty):

    prompt = f"Generate 3 quizzes based on the {difficulty}. Make sure to add markdown to differentiate the options. Add correct answer too,after the quiz"


    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[image,prompt]
    )

    return response.text 