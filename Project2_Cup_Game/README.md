# Project 2: Interactive Vision & Voice Cup Game (Group 5)

**Team Members (Group 5):** Sergio Sanchez, Richard Fox, Carlos Matias

## Problem
Track a hidden target object under moving opaque cups in real time on a quadruped robot using only a single RGB camera, ultrasonic rangefinder, and voice commands.

## Approach
* **Floor-ROI Dual-Channel HSV Segmentation:** Masks the upper 35% of the frame to eliminate ceiling/wall glare and isolates blue cups and an orange target using morphological open/close filtering.
* **Centroid Lock During Shuffles:** Locks onto the cup closest to the target last-seen coordinates (`WAIT_COVER -> TRACKING`) and updates its position via nearest-neighbor Euclidean matching (`< 220 px`) as cups move.
* **Voice-Triggered Reveal:** Responds to spoken prompts (`"Cup game"`, `"Where is the ball?"`), walks forward until ultrasonic distance reaches `38.0 cm`, and reacts with tail wagging or head shaking when the cup is lifted.

## How to Run
```bash
sudo python3 pidog_cup_game.py
```
