# JARVIS - Simple AI Voice Assistant

# ---- Install these (in terminal / CMD) ----
# pip install SpeechRecognition
# pip install pyttsx3
# pip install pywhatkit
# pip install wikipedia
# pip install pyaudio   # or use conda install -c anaconda pyaudio

import speech_recognition as AA
import pyttsx3
import pywhatkit
import datetime
import wikipedia

# ---------------- Text-to-Speech Setup ----------------
machine = pyttsx3.init()  # initialize TTS engine

# Optional: change voice or speaking rate
voices = machine.getProperty('voices')
# Pick a different voice if available (0 = male-ish, 1 = female-ish typically)
if len(voices) > 1:
    machine.setProperty('voice', voices[1].id)

machine.setProperty('rate', 175)  # speaking speed


def talk(text: str) -> None:
    """Speak out the given text."""
    print(f"Jarvis: {text}")
    machine.say(text)
    machine.runAndWait()


# ---------------- Speech Recognition Setup ----------------
listener = AA.Recognizer()


def take_instruction() -> str:
    """Listen to microphone and convert speech to lowercased text containing 'jarvis'."""
    try:
        with AA.Microphone() as source:
            print("Listening...")
            listener.pause_threshold = 0.8
            listener.energy_threshold = 300
            audio = listener.listen(source, timeout=5, phrase_time_limit=7)

        print("Recognizing...")
        instruction = listener.recognize_google(audio)
        instruction = instruction.lower()
        print(f"You said: {instruction}")
        return instruction

    except AA.WaitTimeoutError:
        print("Listening timed out. No speech detected.")
        return ""

    except AA.UnknownValueError:
        print("Could not understand audio.")
        return ""

    except AA.RequestError as e:
        print(f"Could not request results from Google Speech API; {e}")
        return ""

    except Exception as e:
        print(f"Unexpected error: {e}")
        return ""


# ---------------- Core Command Handler ----------------
def run_jarvis():
    """Main loop to process voice commands."""
    instruction = take_instruction()

    if not instruction:
        return

    # Only react if 'jarvis' is mentioned
    if "jarvis" not in instruction:
        return

    # Remove the wake word so we can parse the rest
    instruction = instruction.replace("jarvis", "").strip()

    # ---- Play YouTube video ----
    if "play" in instruction:
        song = instruction.replace("play", "").strip()
        if song:
            talk(f"Playing {song} on YouTube.")
            pywhatkit.playonyt(song)
        else:
            talk("Please tell me what you want me to play.")

    # ---- Tell the time ----
    elif "time" in instruction:
        now = datetime.datetime.now()
        current_time = now.strftime("%I:%M %p")
        talk(f"The time is {current_time}.")

    # ---- Wikipedia: who is / what is ----
    elif "who is" in instruction or "what is" in instruction:
        try:
            query = instruction.replace("who is", "").replace("what is", "").strip()
            if query:
                talk(f"Searching Wikipedia for {query}.")
                summary = wikipedia.summary(query, sentences=2)
                talk(summary)
            else:
                talk("Please tell me what you want to know.")
        except wikipedia.exceptions.DisambiguationError as e:
            talk("Your query is ambiguous. Please be more specific.")
            print(f"Disambiguation options: {e.options[:5]}")
        except wikipedia.exceptions.PageError:
            talk("I could not find anything on Wikipedia about that.")
        except Exception as e:
            talk("Something went wrong while accessing Wikipedia.")
            print(f"Wikipedia error: {e}")

    # ---- Small talk / fallback ----
    elif "hello" in instruction or "hi" in instruction:
        talk("Hello, I am Jarvis. How can I help you?")
    elif "how are you" in instruction:
        talk("I am fine. How can I assist you today?")
    elif "stop" in instruction or "goodbye" in instruction or "exit" in instruction:
        talk("Goodbye. Shutting down.")
        raise SystemExit
    else:
        talk("I did not understand that command. Please try again.")


# ---------------- Main Loop ----------------
if __name__ == "__main__":
    talk("Hello, I am Jarvis. Say 'Jarvis' followed by your command.")
    while True:
        try:
            run_jarvis()
        except KeyboardInterrupt:
            talk("Goodbye.")
            break
        except SystemExit:
            break
        except Exception as e:
            print(f"Error in main loop: {e}")
