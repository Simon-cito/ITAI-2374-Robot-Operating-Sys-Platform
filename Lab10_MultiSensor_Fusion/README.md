# Lab 10: Autonomous Navigation & Multi-Sensor Fusion

## Problem
Arbitrate immediate physical safety reflexes alongside high-level semantic behaviors on a quadruped robot operating in dynamic indoor environments.

## Multi-Sensor Architecture
* **Ultrasonic Ranging (`HC-SR04`):** Triggers immediate forward gait halt when distance crosses threshold, scanning side clearance before pivoting.
* **Inertial Measurement (`MPU6050 6-Axis IMU`):** Detects sudden vertical acceleration and pitch shift when lifted off the floor, triggering mid-air leg stabilization and safe touchdown recovery.
* **Capacitive Touch Strip (`dual_touch`):** Interrupts autonomous patrol for human-robot tactile interaction and RGB LED state changes.
* **Local Gemma 2B Integration:** Delegates expressive posture and vocal states (`stand`, `sit`, `lie`, `wag_tail`, `bark`, `howling`, `pant`, `nod`, `shake_head`) via strict JSON routing.
