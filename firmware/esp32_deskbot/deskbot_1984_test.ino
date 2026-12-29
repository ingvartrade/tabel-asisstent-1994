/*
 * DeskBot 1984 v2.0 - Hardware Bring-Up and Bench Test Sketch
 * Board: ESP32 Dev Module (30-pin ESP-WROOM-32)
 *
 * Verifies every subsystem before final case closure:
 *   1. 0.96" I2C SSD1306 OLED (animated blinking / tracking retro eyes)
 *   2. SG-90 pan servo via 16T:24T gear drive (gentle left-right sweep)
 *   3. DFRobot Gravity DFR0030 capacitive touch sensor on top keycap
 *   4. Dual-bus I2S pin definitions (I2S0 = SPH0645LM4H mic, I2S1 = MAX98357 amp)
 *
 * Required Arduino Libraries:
 *   - Adafruit GFX Library
 *   - Adafruit SSD1306
 *   - ESP32Servo
 *
 * SAFETY:
 *   - Flip rear MTS-102 power switch OFF before connecting microUSB to PC.
 *   - SPH0645LM4H mic MUST run on 3.3V only (never 5V).
 *   - Digital speaker gain is capped at 0.55 to protect the 0.5W MG24-15 speaker.
 */

#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <ESP32Servo.h>
#include <driver/i2s.h>
#include <math.h>

// ---------------------------------------------------------------------------
// Verified DeskBot 1984 v2.0 GPIO Pinout (0 strapping pin conflicts)
// ---------------------------------------------------------------------------
static constexpr int PIN_OLED_SDA   = 21;
static constexpr int PIN_OLED_SCL   = 22;

static constexpr int PIN_SERVO_PAN  = 13;
static constexpr int PIN_TOUCH_SIG  = 4;

// I2S0: Adafruit SPH0645LM4H MEMS Microphone (3.3V ONLY, SEL tied to GND)
static constexpr int PIN_MIC_BCLK   = 32;
static constexpr int PIN_MIC_LRCL   = 33;
static constexpr int PIN_MIC_DOUT   = 34;

// I2S1: DFRobot MAX98357 Class-D Amplifier -> MG24-15 0.5W 8-Ohm Speaker
static constexpr int PIN_AMP_BCLK   = 26;
static constexpr int PIN_AMP_LRC    = 25;
static constexpr int PIN_AMP_DIN    = 27;

// ---------------------------------------------------------------------------
// Hardware Constants
// ---------------------------------------------------------------------------
static constexpr int SCREEN_W       = 128;
static constexpr int SCREEN_H       = 64;
static constexpr uint8_t OLED_ADDR  = 0x3C;

// Gear ratio is 16T (servo) : 24T (head) = 1 : 1.5 reduction.
// Servo sweep 45..135 deg produces +/-30 deg smooth head pan.
static constexpr int PAN_CENTER_DEG = 90;
static constexpr int PAN_LEFT_DEG   = 48;
static constexpr int PAN_RIGHT_DEG  = 132;

// Cap output amplitude at 55% for 0.5W MG24-15 speaker longevity.
static constexpr float AMP_MAX_GAIN = 0.55f;
static constexpr int AUDIO_RATE_HZ  = 16000;

Adafruit_SSD1306 oled(SCREEN_W, SCREEN_H, &Wire, -1);
Servo panServo;

bool oledReady = false;
unsigned long lastBlinkMs = 0;
bool isBlinking = false;

// ---------------------------------------------------------------------------
// Retro 1984 CRT Face Renderer
// ---------------------------------------------------------------------------
void drawFace(int gazeX, bool blink, bool happy) {
  if (!oledReady) return;
  oled.clearDisplay();

  const int leftEyeX  = 34 + gazeX;
  const int rightEyeX = 76 + gazeX;
  const int eyeY      = 16;

  if (blink) {
    oled.fillRect(leftEyeX,  eyeY + 8, 18, 3, SSD1306_WHITE);
    oled.fillRect(rightEyeX, eyeY + 8, 18, 3, SSD1306_WHITE);
  } else if (happy) {
    oled.fillRoundRect(leftEyeX,  eyeY + 2, 18, 14, 4, SSD1306_WHITE);
    oled.fillRoundRect(rightEyeX, eyeY + 2, 18, 14, 4, SSD1306_WHITE);
    oled.fillRect(leftEyeX + 2,  eyeY + 10, 14, 8, SSD1306_BLACK);
    oled.fillRect(rightEyeX + 2, eyeY + 10, 14, 8, SSD1306_BLACK);
  } else {
    oled.fillRoundRect(leftEyeX,  eyeY, 18, 20, 3, SSD1306_WHITE);
    oled.fillRoundRect(rightEyeX, eyeY, 18, 20, 3, SSD1306_WHITE);
  }

  // Minimalist 1984 pixel mouth bar
  const int mouthX = 52 + (gazeX / 2);
  if (happy) {
    oled.fillRoundRect(mouthX - 4, 46, 32, 6, 3, SSD1306_WHITE);
  } else {
    oled.fillRect(mouthX, 48, 24, 4, SSD1306_WHITE);
  }

  oled.display();
}

// ---------------------------------------------------------------------------
// I2S1 Speaker Startup Chime (MAX98357 + MG24-15)
// ---------------------------------------------------------------------------
void initAmpI2S1() {
  i2s_config_t cfg = {};
  cfg.mode = (i2s_mode_t)(I2S_MODE_MASTER | I2S_MODE_TX);
  cfg.sample_rate = AUDIO_RATE_HZ;
  cfg.bits_per_sample = I2S_BITS_PER_SAMPLE_16BIT;
  cfg.channel_format = I2S_CHANNEL_FMT_ONLY_LEFT;
  cfg.communication_format = I2S_COMM_FORMAT_STAND_I2S;
  cfg.intr_alloc_flags = ESP_INTR_FLAG_LEVEL1;
  cfg.dma_buf_count = 4;
  cfg.dma_buf_len = 256;
  cfg.use_apll = false;
  cfg.tx_desc_auto_clear = true;

  i2s_pin_config_t pins = {};
  pins.bck_io_num   = PIN_AMP_BCLK;
  pins.ws_io_num    = PIN_AMP_LRC;
  pins.data_out_num = PIN_AMP_DIN;
  pins.data_in_num  = I2S_PIN_NO_CHANGE;

  i2s_driver_install(I2S_NUM_1, &cfg, 0, nullptr);
  i2s_set_pin(I2S_NUM_1, &pins);
  i2s_zero_dma_buffer(I2S_NUM_1);
}

void playToneHz(float freqHz, int durationMs) {
  const int totalSamples = (AUDIO_RATE_HZ * durationMs) / 1000;
  int16_t buf[256];
  int generated = 0;

  while (generated < totalSamples) {
    int chunk = min(256, totalSamples - generated);
    for (int i = 0; i < chunk; ++i) {
      float t = (float)(generated + i) / (float)AUDIO_RATE_HZ;
      float env = 1.0f;
      if (generated + i > totalSamples - 320) {
        env = (float)(totalSamples - (generated + i)) / 320.0f;
      }
      buf[i] = (int16_t)(sinf(2.0f * PI * freqHz * t) * 14000.0f * AMP_MAX_GAIN * env);
    }
    size_t written = 0;
    i2s_write(I2S_NUM_1, buf, chunk * sizeof(int16_t), &written, portMAX_DELAY);
    generated += chunk;
  }
  i2s_zero_dma_buffer(I2S_NUM_1);
}

// ---------------------------------------------------------------------------
// I2S0 Microphone Init (Adafruit SPH0645LM4H)
// ---------------------------------------------------------------------------
void initMicI2S0() {
  i2s_config_t cfg = {};
  cfg.mode = (i2s_mode_t)(I2S_MODE_MASTER | I2S_MODE_RX);
  cfg.sample_rate = AUDIO_RATE_HZ;
  cfg.bits_per_sample = I2S_BITS_PER_SAMPLE_32BIT;
  cfg.channel_format = I2S_CHANNEL_FMT_ONLY_LEFT;
  cfg.communication_format = I2S_COMM_FORMAT_STAND_I2S;
  cfg.intr_alloc_flags = ESP_INTR_FLAG_LEVEL1;
  cfg.dma_buf_count = 4;
  cfg.dma_buf_len = 256;
  cfg.use_apll = false;

  i2s_pin_config_t pins = {};
  pins.bck_io_num   = PIN_MIC_BCLK;
  pins.ws_io_num    = PIN_MIC_LRCL;
  pins.data_out_num = I2S_PIN_NO_CHANGE;
  pins.data_in_num  = PIN_MIC_DOUT;

  i2s_driver_install(I2S_NUM_0, &cfg, 0, nullptr);
  i2s_set_pin(I2S_NUM_0, &pins);
}

void movePanSmooth(int fromDeg, int toDeg, int stepDelayMs = 15) {
  int step = (toDeg >= fromDeg) ? 1 : -1;
  for (int pos = fromDeg; pos != toDeg; pos += step) {
    panServo.write(pos);
    int gaze = map(pos, PAN_LEFT_DEG, PAN_RIGHT_DEG, -10, 10);
    drawFace(gaze, false, false);
    delay(stepDelayMs);
  }
  panServo.write(toDeg);
}

void setup() {
  Serial.begin(115200);
  delay(200);
  Serial.println("\n[DeskBot 1984 v2.0] Starting hardware self-test...");

  pinMode(PIN_TOUCH_SIG, INPUT);

  Wire.begin(PIN_OLED_SDA, PIN_OLED_SCL);
  oledReady = oled.begin(SSD1306_SWITCHCAPVCC, OLED_ADDR);
  Serial.println(oledReady ? "[OK] OLED 0.96\" SSD1306 initialized" : "[WARN] OLED not found at 0x3C");

  panServo.setPeriodHertz(50);
  panServo.attach(PIN_SERVO_PAN, 500, 2400);
  panServo.write(PAN_CENTER_DEG);
  Serial.println("[OK] SG-90 pan servo centered at 90 deg");

  initAmpI2S1();
  initMicI2S0();
  Serial.println("[OK] I2S0 (SPH0645) and I2S1 (MAX98357) ready");

  drawFace(0, false, true);
  playToneHz(523.25f, 110);  // C5
  playToneHz(783.99f, 160);  // G5
  delay(400);

  // Brief pan range test (+/-30 deg head travel via 16T:24T gear drive)
  movePanSmooth(PAN_CENTER_DEG, PAN_LEFT_DEG, 14);
  delay(250);
  movePanSmooth(PAN_LEFT_DEG, PAN_RIGHT_DEG, 14);
  delay(250);
  movePanSmooth(PAN_RIGHT_DEG, PAN_CENTER_DEG, 14);
  Serial.println("[OK] Hardware self-test complete. Tap top keycap to test touch + chime.");
}

void loop() {
  // 1. Check capacitive touch sensor on top roof keycap
  if (digitalRead(PIN_TOUCH_SIG) == HIGH) {
    Serial.println("[TOUCH] Top keycap tapped!");
    drawFace(0, false, true);
    playToneHz(659.25f, 90);
    playToneHz(880.00f, 130);
    movePanSmooth(PAN_CENTER_DEG, PAN_CENTER_DEG + 18, 12);
    movePanSmooth(PAN_CENTER_DEG + 18, PAN_CENTER_DEG - 18, 12);
    movePanSmooth(PAN_CENTER_DEG - 18, PAN_CENTER_DEG, 12);
    while (digitalRead(PIN_TOUCH_SIG) == HIGH) {
      delay(20);
    }
  }

  // 2. Sample SPH0645LM4H mic energy once per second for Serial diagnostics
  static unsigned long lastMicLogMs = 0;
  if (millis() - lastMicLogMs > 1000) {
    lastMicLogMs = millis();
    int32_t samples[64];
    size_t bytesRead = 0;
    if (i2s_read(I2S_NUM_0, samples, sizeof(samples), &bytesRead, 20) == ESP_OK && bytesRead > 0) {
      int count = bytesRead / sizeof(int32_t);
      long long peak = 0;
      for (int i = 0; i < count; ++i) {
        // SPH0645 outputs 18-bit signed PCM left-aligned in 32-bit frames
        long val = abs(samples[i] >> 14);
        if (val > peak) peak = val;
      }
      Serial.printf("[MIC] I2S0 peak level: %lld\n", peak);
    }
  }

  // 3. Natural idle blink every 3.5 seconds
  unsigned long now = millis();
  if (!isBlinking && now - lastBlinkMs > 3500) {
    isBlinking = true;
    lastBlinkMs = now;
    drawFace(0, true, false);
  } else if (isBlinking && now - lastBlinkMs > 140) {
    isBlinking = false;
    drawFace(0, false, false);
  }
}
