# PC Voice Bridge Architecture

DeskBot 1984 uses a thin-client architecture so an inexpensive `ESP32 DevKit 30-pin` (520 KB SRAM, no external PSRAM required) can run full conversational AI without cloud latency or expensive onboard compute.

## Data Flow

```text
  [Top Touch Keycap (GPIO 4)]
        │ Tap to talk
        ▼
  [ESP32 DevKit 30-pin]
        │ 1. Capture 16 kHz PCM from Adafruit SPH0645LM4H (I2S0)
        │ 2. Stream raw PCM or WAV over local Wi-Fi (WebSocket / HTTP POST)
        ▼
  [PC Companion Server (Python / FastAPI)]
        │ 3. Speech-to-Text (Whisper / faster-whisper locally or cloud STT)
        │ 4. LLM Response + optional emotion/pan tag (e.g. happy, curious, angle)
        │ 5. Text-to-Speech -> 16 kHz mono 16-bit PCM (Piper TTS / Edge-TTS / OpenAI)
        ▼
  [ESP32 DevKit 30-pin]
        │ 6. Play PCM stream through DFRobot MAX98357 (I2S1, max gain <= 60%)
        │ 7. Update OLED 0.96" eyes + SG-90 pan angle
```

## Audio Format Notes

- **SPH0645LM4H capture (`I2S0`):** outputs 18-bit signed audio left-aligned inside 32-bit I2S words (`SEL` tied to `GND` for left channel). Right-shift each 32-bit sample by `14` bits on the ESP32 (`int16_t s = sample32 >> 14`) before transmitting 16-bit little-endian PCM at `16000 Hz` (`32 KB/s`, easily handled by ESP32 Wi-Fi).
- **MAX98357 playback (`I2S1`):** accepts standard 16-bit signed mono PCM at `16000 Hz` or `22050 Hz`. Keep digital amplitude scaled to `<= 0.60` so the `0.5W` `MG24-15` speaker stays clear and undistorted.
- **Push-to-talk trigger:** tapping the `DFRobot DFR0030` touch keycap (`GPIO 4`) starts a recording window without needing continuous wake-word detection on the ESP32, extending the `620 mAh` LiPo battery runtime.
