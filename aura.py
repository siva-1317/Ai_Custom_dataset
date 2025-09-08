import speech_recognition as sd
import pyttsx3
import os
import google.generativeai as aura
import PyPDF2

DATASET_FOLDER = r"C:\Users\sathy\Downloads\ai\dataset"   # <-- your PDF folder

try:
    API_KEY='AIzaSyApePtMbMz-tZ6NDO_9qzqbzQ2h5lSefu8'
    aura.configure(api_key=API_KEY)
except Exception as d:
    print("API configuration error : ",d)
    exit(1)

generation_config = {
    "temperature": 0.9,
    "top_p": 0.9,
    "max_output_tokens": 4096,
    "response_mime_type": "text/plain",
}

model = aura.GenerativeModel(
    model_name="gemini-1.5-flash",
    generation_config=generation_config,
    system_instruction = """You are Aura, you some datasets you just answers related to the dataset if any other questions just tell i am not trained that
  
    """
)

# ========== PDF LOADER ==========
def load_pdfs(folder_path):
    text_data = ""
    for file in os.listdir(folder_path):
        if file.endswith(".pdf"):
            with open(os.path.join(folder_path, file), "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text_data += page.extract_text() + "\n"
    return text_data

# load dataset once at start
pdf_knowledge = load_pdfs(DATASET_FOLDER)

# ========== SPEECH ==========
mic = sd.Recognizer()
engine = pyttsx3.init()

voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)
engine.setProperty("rate", 140)
engine.setProperty("volume", 1.0)

def talk(text):
    print(text)
    engine.say(text)
    engine.runAndWait()

# ========== MAIN LOOP ==========
try:
    with sd.Microphone() as source:
        talk("Hi, I am Aura, AI powered engine.")
        while True:
            talk("waiting for your response...")
            voice = mic.listen(source)

            # quick test option with input() if mic fails
            command = input("Talk to Aura: ").lower()
            if command == 'exit':
                break

            try:
                # send user query + dataset context to model
                response = model.generate_content(
                    f"User asked: {command}\n\n"
                    f"Here is relevant knowledge from local dataset:\n{pdf_knowledge[:3000]}"
                )
                talk(response.text)
            except Exception as s:
                print("AI response error:", s)
except Exception as ds:
    print("mic access error:", ds)
    talk("microphone error")
