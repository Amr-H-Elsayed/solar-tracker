# Dual-Sensor Solar Tracker (ESP32 + MicroPython)

A single-axis solar tracker prototype built and validated in **Wokwi** using an **ESP32 DevKit**, two photoresistor (LDR) light sensor modules, and a hobby servo motor. The control loop tracks the brighter side smoothly while filtering out noise, jitter, and low-light hunting.

## Features

- **Dual-sensor differential tracking:** Compares left and right analog light readings (`ADC1`) to steer the servo toward the brighter side.
- **Deadband filtering:** Ignores small sensor differences to prevent continuous servo jitter around equal light levels.
- **Low-light / night hold:** Holds position when both sensors drop below a minimum irradiance threshold instead of chasing ambient noise.
- **Proportional step control & clamping:** Limits step speed and clamps output angles to safe mechanical bounds (`0°–180°`).
- **Simulation-first workflow:** Fully testable in Wokwi using interactive `lux` sliders before flashing onto physical hardware.

## Hardware & Wiring

| Component | Module Pin | ESP32 Pin | Notes |
| --- | --- | --- | --- |
| **Left Light Sensor** (`wokwi-photoresistor-sensor`) | `VCC` / `GND` / `AO` | `3V3` / `GND` / `GPIO 34` | `ADC1_6` (reliable alongside Wi-Fi) |
| **Right Light Sensor** (`wokwi-photoresistor-sensor`) | `VCC` / `GND` / `AO` | `3V3` / `GND` / `GPIO 35` | `ADC1_7` (reliable alongside Wi-Fi) |
| **Servo Motor** (`wokwi-servo`) | `V+` / `GND` / `PWM` | `5V` / `GND` / `GPIO 18` | 50 Hz PWM signal |

## Control Logic Overview

1. Read both analog sensors (`0–4095` at 12-bit resolution with `ADC.ATTN_11DB`).
2. Apply optional gain calibration (`RIGHT_GAIN`) if one sensor reads slightly lower than the other.
3. If both readings are below `MIN_LIGHT`, keep the current angle.
4. Calculate `diff = left - right`. If `abs(diff) <= DEADBAND`, hold position.
5. Step proportionally (capped by `MAX_STEP_DEG`), clamp to `[MIN_ANGLE, MAX_ANGLE]`, and update servo PWM duty cycle.

** SCREENSHOTS: **
<img width="1275" height="596" alt="image" src="https://github.com/user-attachments/assets/28a908dc-20a6-41f3-b720-0b5d485c62b3" />

## Running in Wokwi

1. Open the project in [Wokwi](https://wokwi.com/) with an **ESP32 MicroPython** template.
2. Place the components and wire them using `diagram.json` (or match the table above).
3. Load `main.py` and start the simulation.
4. Click either photoresistor sensor while running to adjust its `lux` slider and verify the servo turns toward the brighter side and settles smoothly.
