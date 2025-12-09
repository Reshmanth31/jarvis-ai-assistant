Jarvis – AI Voice Assistant (Python Project)

Jarvis is a simple AI voice assistant built using Python.  
It listens to your commands, responds with speech, and can perform tasks like:

- Playing YouTube videos  
- Telling the current time  
- Answering questions through Wikipedia  
- Basic greetings and conversational responses  

This project demonstrates real-time speech recognition, text-to-speech processing, and automation using Python libraries.

Features

Voice Interaction:
- Wake word “Jarvis”
- Converts your speech into text using Google Speech Recognition
- Responds using pyttsx3 text-to-speech engine

YouTube Automation:
- Plays any song or video from YouTube using pywhatkit

Time Reporting:
- Tells the current time in human-readable format

Technologies Used:

- Python
- SpeechRecognition  
- PyAudio  
- pyttsx3  
- pywhatkit  
- wikipedia  

Project Structure:

1️⃣ Clone the Repository:
```bash
git clone https://github.com/Reshmanth31/jarvis-ai-assistant.git
cd jarvis-ai-assistant

**Install the Required Libraries:

     pip install -r requirements.txt

**Run the Assistant

     python jarvis.py


How It Works:

Step 1: Listen
 
  instruction = listener.recognize_google(audio)

Step 2: Understand

The wake word “Jarvis” activates command parsing.

Step 3: Respond

Jarvis performs actions based on keywords like play, time, who is, what is, etc.


Future Improvements:

Add alarm & reminder system

Integrate weather information

Add chat-style conversational AI

GUI version using Tkinter / PyQt

Add more automation commands


Contributing:

Pull requests are welcome!
Feel free to fork this repo and improve the assistant.

License

This project is open-source under the MIT License.
