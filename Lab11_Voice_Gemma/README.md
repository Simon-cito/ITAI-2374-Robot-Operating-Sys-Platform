# Lab 11: Offline Voice Interaction & Gemma 2B Multimodal Agent

## Problem
Enable low-latency, offline spoken human-robot interaction on Raspberry Pi 5 where natural-language speech maps deterministically to synchronized speech, sound effects, RGB LEDs, and servo actions.

## Engineering Diagnostics & Calibration
* **Waveform Signal Analysis:** Custom Python 3.13 `wave`/`struct`/`math` diagnostics measured **389 / 32,768 Peak Amplitude** (~1.18% full scale) and **46.97 RMS Energy** on the Google VoiceHAT (`hw:2,0`), proving live hardware capture with heavy attenuation rather than silence.
* **Noise-Floor Calibration:** Recalibrated `recognizer.energy_threshold = 85` (`dynamic_energy_threshold = False`) after verifying `+28 dB` software gain intelligibility.
* **ALSA Audio Separation:** Installed `/usr/bin/flac`, implemented dynamic PyAudio VoiceHAT device binding, and separated `espeak-ng` dynamic speech synthesis from pre-recorded `dog.speak()` WAV effects to prevent ALSA PCM underruns.
* **Structured Edge LLM Routing:** Local Ollama (`gemma2:2b`) outputs strict JSON `{"speech", "action", "led"}` constrained to allowlisted PiDog actions.

## How to Run
```bash
ollama serve &
sudo python3 pidog_voice_gemma.py
```
