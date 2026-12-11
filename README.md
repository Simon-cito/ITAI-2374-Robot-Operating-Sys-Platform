# Sergio Sanchez — ITAI 2374: Robot Operating Systems & Platforms Portfolio

**Student:** Sergio Alejandro Sanchez | **Institution:** Houston Community College | **Instructor:** Professor Sitaram Ayyagari  
**Team:** Group 5 (Sergio Sanchez, Richard Fox, Carlos Matias) — Autonomous Patrol & Cup Game  
**GitHub:** [github.com/Simon-cito](https://github.com/Simon-cito)

## Overview
This repository showcases applied robotics, embedded computer vision, acoustic signal processing, and edge LLM integration developed on the **Raspberry Pi 5 (BCM2712)** and **SunFounder PiDog** quadruped platform.

## Core Skills & Technologies
* **Embedded Robotics & Hardware:** SunFounder PiDog (12-DOF Quadruped + 2-DOF Head), Raspberry Pi 5, Robot HAT V4 (PCA9685 PWM, 12-bit ADC, I2C/SPI/UART), HC-SR04 Ultrasonic Sensor, MPU6050 6-DOF IMU, Capacitive Touch Strip
* **Computer Vision:** OpenCV (HSV Color Thresholding, Centroid Tracking, Floor ROI Filtering, ArUco Fiducial Detection `DICT_4X4_50`), `vilib`, `Picamera2`
* **Audio & Edge LLM Pipelines:** Google VoiceHAT (I2S/ALSA `hw:2,0`), Python `wave`/`struct` Waveform Diagnostics, FLAC Compression, `SpeechRecognition`, Local Ollama (`gemma2:2b` JSON Intent Routing), `espeak-ng` TTS
* **Languages & Tools:** Python 3, Linux/ALSA Diagnostics, Git/GitHub

## Repository Structure

| Folder | Description | Key Technologies |
| :--- | :--- | :--- |
| **[`Project1_Autonomous_Patrol/`](./Project1_Autonomous_Patrol/)** | **Group 5 Project:** Mapless hallway patrol using ArUco landmarks (`ID 0` / `ID 1`), ultrasonic corridor centering, lateral obstacle bypass, and head-pat emergency stop. | OpenCV ArUco, Ultrasonic Ranging, State Machine |
| **[`Project2_Cup_Game/`](./Project2_Cup_Game/)** | **Group 5 Project:** Interactive shell game tracking an orange target and blue cups via dual-channel HSV filtering, nearest-neighbor centroid lock, and voice reveal commands. | OpenCV HSV, Centroid Tracking, SpeechRecognition |
| **[`Lab11_Voice_Gemma/`](./Lab11_Voice_Gemma/)** | **Individual Lab:** End-to-end offline spoken human-robot interaction pipeline with calibrated VoiceHAT gain thresholds (`46.97 RMS` floor) and local Gemma 2B JSON actuation. | Ollama `gemma2:2b`, ALSA/VoiceHAT, `espeak-ng` |
| **[`Lab10_MultiSensor_Fusion/`](./Lab10_MultiSensor_Fusion/)** | **Individual Lab:** Multi-sensor arbitration fusing ultrasonic collision stops, 6-axis IMU lift detection, capacitive touch interrupts, and Gemma 2B semantic states. | HC-SR04, MPU6050 IMU, Capacitive Touch |
| **[`Lab09_Face_Tracking/`](./Lab09_Face_Tracking/)** | **Individual Lab:** Closed-loop proportional (P) head-servo controller tracking human faces in real time with deadband jitter suppression. | `vilib`, Proportional Control, PCA9685 PWM |

## Quick Setup & Dependencies
```bash
git clone [https://github.com/Simon-cito/ITAI-2374-Robot-Operating-Sys-Platform.git](https://github.com/Simon-cito/ITAI-2374-Robot-Operating-Sys-Platform.git)
cd ITAI-2374-Robot-Operating-Sys-Platform
pip install -r requirements.txt
```
*(Note: Hardware I2C/GPIO execution on Raspberry Pi OS requires `sudo python3 <script>.py` and pre-installed SunFounder `robot-hat`, `vilib`, and `pidog` system packages.)*

## Demonstration Videos (Group 5)
* **Project 1 — Autonomous Hallway Patrol & Obstacle Bypass:** https://youtu.be/OGQG5ekelLM
* **Project 2 — Interactive Vision & Voice Cup Game:** https://youtu.be/LY1cftPHqOA
