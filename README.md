# Smart Home Welcome System

An ESP32-S3 based home automation system that detects door activity and automatically triggers a personalized welcome experience.

## Features

- Door detection using an HC-SR04 ultrasonic sensor
- Wi-Fi communication between ESP32 and a Flask server
- HTTP-based data transmission
- Automated music playback
- Fullscreen graphical welcome interface
- Telegram notifications
- 5-minute cooldown mechanism

## Technologies

| Component | Technology |
|---|---|
| Microcontroller | ESP32-S3 |
| Sensor | HC-SR04 |
| Firmware | C++ / Arduino |
| Development Environment | PlatformIO |
| Backend | Python / Flask |
| Interface | Tkinter |
| Communication | Wi-Fi / HTTP |
| Notifications | Telegram Bot API |

## System Architecture

```text
HC-SR04 → ESP32-S3 → HTTP POST → Flask Server
                                    ├── Music Playback
                                    ├── Welcome Interface
                                    └── Telegram Notification

![System Architecture](docs/system-architecture.png)

## Wiring Diagram

![Wiring Diagram](docs/wiring-diagram.png)
```

## Project Structure

```text
Smart-Home-Welcome/
├── firmware/
├── server/
├── interface/
└── .gitignore
```

## Future Improvements

- DHT11 temperature and humidity integration
- Dynamic environmental data display
- Automatic server startup
- Improved endpoint security

- ## Hardware Prototype

<p align="center">
  <img src="docs/cicuit1.webp" width="350">
  <img src="docs/circuit2.webp" width="350">
</p>

## Welcome Interface

![Welcome Interface](docs/ss.webp)

## Author

Mehmet Ali Sayan

Electrical & Electronics Engineering and Mathematics & Computer Science

[GitHub](https://github.com/syndevntech)
