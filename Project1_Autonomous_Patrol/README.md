# Project 1: Autonomous Hallway Patrol & Obstacle Bypass

## Problem
Navigate an indoor corridor autonomously between two checkpoints without pre-built LiDAR maps or GPS, while staying centered between walls, evading unexpected obstacles, and supporting instant human emergency stops.

## Approach
* **ArUco Landmark Navigation:** Uses OpenCV (`DICT_4X4_50`) to detect Turnaround Marker (`ID 1`) and Home Marker (`ID 0`), triggering 180-degree turns based on apparent marker pixel width (`MARKER_TRIGGER_PX = 18`).
* **Corridor Centering & Obstacle Bypass:** Polls the HC-SR04 ultrasonic sensor (`STOP_DISTANCE_CM = 48 cm`) and scans left/right at `+-75 deg` yaw to stay centered and execute a 6-step lateral bypass around obstacles.
* **Hardware Safety Guardrails:** Continuously checks the head `dual_touch` sensor for an immediate `EmergencyStop` interrupt and logs JSONL telemetry events.

## How to Run
```bash
sudo python3 pidog_patrol.py
```
