# Lab 09: Vision-Guided Behavior — Closed-Loop Face Tracking

## Problem
Bridge live CSI camera perception with real-time dual-axis head servo actuation without mechanical jitter or `/dev/video*` resource locks.

## Approach
* **Proportional (P) Controller:** Computes pixel offset (`Error_X`, `Error_Y`) between the detected face bounding-box centroid and frame center, converting displacement into clamped yaw (`-80 deg` to `+80 deg`) and pitch (`-35 deg` to `+30 deg`) servo updates.
* **Deadband & Smoothing:** Applies a `+-10 px` deadband window and centroid moving-average filter to eliminate stationary servo hunting.
* **Camera Lock Resolution:** Disabled background `pidog_app.service` to guarantee exclusive `Picamera2` / `vilib` access.
