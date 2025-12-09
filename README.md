# 🚗 SteerSense — AI Hand-Tracking Game Controller

**SteerSense turns your webcam into a virtual steering wheel — letting you drive games using nothing but your hands.**

Built for ultra-low-latency steering, SteerSense is fast enough to control real driving games like **Slowroads.io**, **GTA V (Story Mode)**, and any game that uses **WASD** or **Arrow Keys**.

---

## ⚡ Why SteerSense?

Most gesture-controlled driving projects feel laggy and imprecise.
SteerSense was engineered to achieve **real-time responsiveness**, even on mid-range hardware.

### 🚀 What makes it so fast?

#### 🧠 1. Smart Frame Skipping

MediaPipe inference runs every **N frames**, keeping recognition stable while maximizing FPS.

#### 🎚️ 2. PWM Steering (Analog from Digital Keys)

Keyboards are binary — ON/OFF.
SteerSense converts hand rotation into _analog steering intensity_ using **Pulse Width Modulation**, simulating the smoothness of a real car steering wheel.

#### 🎯 3. Zero-Overhead Rendering

Only essential visuals are drawn.
No skeletons, no unnecessary overlays → maximum speed.

---

## 🧠 Tech Stack

- **Python 3**
- **OpenCV** — webcam capture & vision
- **MediaPipe** — fast hand tracking
- **Keyboard / PyAutoGUI** — virtual key injection
- **Custom Steering Engine** — smoothing, PWM, deadzones

---

## 🛠️ Setup

### 1. Create & activate a virtual environment

```bash
# Windows
python -m venv venv
.\venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Run SteerSense

```bash
python main.py
```

---

### 4. Open your game

SteerSense works with any game controlled by:

- **WASD**
- **Arrow keys**

Recommended games:

- Slowroads.io
- GTA V (Story Mode)
- City Car Driving
- Euro Truck Simulator
- Roblox driving games
- Asphalt 9 (Windows)

> **Note:** Do _not_ use SteerSense in GTA Online or any anti-cheat-protected online game.

---

## 🕹️ Controls & Gestures

| Gesture                              | Action           |
| ------------------------------------ | ---------------- |
| ✋✋ Hold both hands up              | Enable steering  |
| ↩ Rotate hands like a steering wheel | Steer left/right |
| 🤜🤛 Both fists                      | **Gas**          |
| 👐 Hands open                        | **Brake**        |
| ↔ One fist only                      | Neutral / coast  |
| **Q**                                | Quit SteerSense  |

---

## ⚙️ Configuration

All key mappings & behavior live inside `config.py`.

Example (WASD mode):

```python
KEY_LEFT  = 'a'
KEY_RIGHT = 'd'
KEY_UP    = 'w'
KEY_DOWN  = 's'
```

Change to arrow keys if your game uses arrows:

```python
KEY_LEFT  = 'left'
KEY_RIGHT = 'right'
KEY_UP    = 'up'
KEY_DOWN  = 'down'
```

Tune advanced behavior:

- `DEADZONE_ANGLE`
- `MAX_TURN_ANGLE`
- `PWM_CYCLE_SECONDS`
- `SMOOTHING_ALPHA`
- `PROCESS_EVERY_N_FRAMES`

---

## 🚀 Advanced Features

### 🌀 Analog Steering via PWM

The steering angle → steering intensity curve is non-linear for smooth control.

### 🛞 Wrist-based Steering

SteerSense tracks wrist positions only (not full skeleton) for maximum FPS.

### 🧠 Adaptive Smoothing

Low-latency blending eliminates jitter without introducing noticeable delay.

### 🎮 Game-Friendly Input

Uses `keyboard` for reliable key presses in full-screen games.

---

## 🧪 Development

Run SteerSense in debug mode to see FPS, steering bars, hand tracking, and pedal states:

```python
python main.py
```

Everything runs inside OpenCV’s display window.

---

## ⚠️ Safety & Notes

- Do **not** use SteerSense in online multiplayer games with anti-cheat.
- Lighting conditions affect hand tracking accuracy.
- Keep hands visible + separated for best results.

---

## 🏁 Roadmap

- [ ] Add handbrake gesture
- [ ] Add manual gear shift gestures
- [ ] Add UI calibration mode
- [ ] Add mouse-mode steering for PC games

---

## 🎉 Credits

Made with ❤️ using:

- MediaPipe
- OpenCV
- Python
- Coffee
- A refusal to accept that "Python is too slow"
