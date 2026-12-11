import json
import subprocess
import speech_recognition as sr
import ollama
from pidog import Pidog

SYSTEM_PROMPT = """
You are the autonomous AI brain of a robotic quad dog named PiDog.
Allowed actions: ['stand', 'sit', 'lie', 'wag_tail', 'bark', 'howling', 'pant', 'nod', 'shake_head']
Respond ONLY with valid JSON: {"speech": "string", "action": "string", "led": "string"}
"""

ALLOWED_ACTIONS = {
    "stand", "sit", "lie", "wag_tail", "bark",
    "howling", "pant", "nod", "shake_head"
}


def play_speech_and_sound(dog: Pidog, action: str, speech: str) -> None:
    """Route canine WAV effects through dog.speak() and dynamic speech via espeak-ng."""
    sound_map = {
        "bark": "single_bark_1",
        "howling": "howling",
        "pant": "pant",
    }
    if action in sound_map:
        dog.speak(sound_map[action])
    if speech:
        subprocess.run(["espeak-ng", "-s", "150", "-p", "55", speech], check=False)


def main() -> None:
    dog = Pidog()
    recognizer = sr.Recognizer()
    # Calibrated to Google VoiceHAT (hw:2,0) ~46.97 RMS noise floor
    recognizer.energy_threshold = 85
    recognizer.dynamic_energy_threshold = False
    recognizer.pause_threshold = 0.8

    dog.do_action("stand", speed=70)
    dog.wait_all_done()

    try:
        with sr.Microphone() as source:
            print("PiDog Voice-Gemma controller listening...")
            while True:
                audio = recognizer.listen(source)
                try:
                    user_text = recognizer.recognize_google(audio)
                    print(f"Heard: {user_text}")
                except sr.UnknownValueError:
                    continue

                response = ollama.chat(
                    model="gemma2:2b",
                    messages=[
                        {"role": "system", "content": SYSTEM_PROMPT},
                        {"role": "user", "content": user_text},
                    ],
                    format="json",
                )
                decision = json.loads(response["message"]["content"])
                action = decision.get("action", "nod")
                if action not in ALLOWED_ACTIONS:
                    action = "nod"

                led_color = decision.get("led", "cyan")
                speech = decision.get("speech", "")

                dog.rgb_strip.set_mode("breath", led_color, bps=2)
                play_speech_and_sound(dog, action, speech)
                dog.do_action(action, speed=70)
                dog.wait_all_done()
    except KeyboardInterrupt:
        pass
    finally:
        dog.do_action("lie", speed=60)
        dog.wait_all_done()
        dog.close()


if __name__ == "__main__":
    main()
