/*
 * ============================================================================
 * Smart Cradle Concept 4 (1x1x1 ft Scale Prototype) — ESP32 DevKit V1 Firmware
 * ============================================================================
 * Features:
 *   - 20 kHz Ultrasonic Soft-Start LEDC PWM Rocking (IRLZ44N MOSFET, <40 dB)
 *   - Stationary Frame Hardware Cutoff (K1 NO Relay + SW1 NC E-Stop + SW4 ±6 deg Limit)
 *   - Pulsed Microamp Stainless-Thread Wetness Grid (GPIO27 -> 100k -> GPIO36 ADC1)
 *   - DHT22 Nursery Comfort Monitor (Temp 20-30 C, RH <= 75%)
 *   - DFPlayer Mini Lullaby Playback (UART2 9600 bps, 1k hum-suppression)
 *   - Adult-Supervision Acknowledgement Loop (Option 5: alerts repeat until Ack)
 *   - Offline DS3231-Timestamped CSV Logging to MicroSD (/cradle_log.csv) + SPIFFS
 *   - Local Wi-Fi Web Control & Telemetry Dashboard + BLE GATT Control Service
 *
 * Safety Disclaimer (PDF Page 7 Rules):
 *   Assisting device only — never replaces adult supervision. Not a medical or
 *   breathing monitor. Sleep surface remains 0 deg flat. Test with dummies only.
 * ============================================================================
 */

#include <Arduino.h>
#include <Wire.h>
#include <SPI.h>
#include <SD.h>
#include <SPIFFS.h>
#include <WiFi.h>
#include <WebServer.h>
#include <BLEDevice.h>
#include <BLEServer.h>
#include <BLEUtils.h>
#include <BLE2902.h>
#include <DHT.h>
#include <RTClib.h>
#include <DFRobotDFPlayerMini.h>

// -------------------- 1. CONFLICT-FREE GPIO PIN MAP -------------------------
static constexpr uint8_t PIN_WET_ADC     = 36; // ADC1_CH0 (Input only, Wi-Fi safe)
static constexpr uint8_t PIN_SW_ROCK     = 39; // Input only, ext 10k pull-up + 100nF
static constexpr uint8_t PIN_MAINS_SNS   = 34; // Input only, 100k/33k divider (AC OK)
static constexpr uint8_t PIN_ESTOP_SNS   = 35; // Input only, ext 10k pull-up (LOW=tripped)
// GPIO32 & GPIO33 left SPARE (no ultrasonic collision sensor needed on stationary base)
static constexpr uint8_t PIN_RELAY_K1    = 25; // HIGH=Engage NO Relay (10k pull-down)
static constexpr uint8_t PIN_MOTOR_PWM   = 26; // 20 kHz LEDC PWM -> 220R -> IRLZ44N
static constexpr uint8_t PIN_WET_EXCIT   = 27; // 45 ms pulsed 3.3V excitation (<=33 uA)
static constexpr uint8_t PIN_DHT_DATA    = 4;  // DHT22 Data (+4.7k pull-up)
static constexpr uint8_t PIN_SW_LIMIT    = 13; // NC Bumper Limit Switch (HIGH=tripped)
static constexpr uint8_t PIN_SW_ACK      = 14; // Tactile Adult Acknowledge (active LOW)
static constexpr uint8_t PIN_DF_RX       = 16; // UART2 RX2 <- DFPlayer TX
static constexpr uint8_t PIN_DF_TX       = 17; // UART2 TX2 -> 1k -> DFPlayer RX
static constexpr uint8_t PIN_SD_CS       = 5;  // VSPI Chip Select
static constexpr uint8_t PIN_BUZZER      = 2;  // 2N2222 NPN Piezo (10k PD keeps LOW boot)
static constexpr uint8_t PIN_ALARM_LED   = 15; // Active-LOW Alarm LED sink (+3V3->330R)

// -------------------- 2. THRESHOLDS & TIMING CONSTANTS ----------------------
static constexpr uint32_t PWM_FREQ_HZ          = 20000; // Ultrasonic, zero audible whine
static constexpr uint8_t  PWM_RES_BITS         = 8;     // 0..255 duty
static constexpr uint8_t  PWM_TARGET_DUTY      = 115;   // ~45% gentle soothing speed
static constexpr uint32_t ROCK_AUTO_STOP_MS    = 600000UL; // 10 min safety auto-stop
static constexpr uint32_t RAMP_STEP_MS         = 30;    // Smooth 1.5 s soft-start ramp
static constexpr uint32_t ENV_POLL_MS          = 2000;
static constexpr uint32_t WET_POLL_MS          = 5000;
static constexpr uint32_t LOG_INTERVAL_MS      = 30000;
static constexpr uint32_t WET_EXCIT_SETTLE_MS  = 45;    // >= 4.5*RC for R8=100k, C3=100nF (tau=10ms)
static constexpr uint16_t WET_THRESHOLD_MV     = 1450;  // Wetness conducts divider (<78k ohm)
static constexpr uint8_t  PWM_LEDC_CHANNEL     = 0;     // Used on Arduino-ESP32 v2.x cores
static constexpr float    TEMP_MIN_C           = 20.0f;
static constexpr float    TEMP_MAX_C           = 30.0f;
static constexpr float    RH_MAX_PCT           = 75.0f;

// Wi-Fi AP fallback + optional STA credentials
const char* AP_SSID = "SmartCradle_C4_AP";
const char* AP_PASS = "cradle1234";

// BLE UUIDs (Nordic UART-style control service)
#define BLE_SVC_UUID "6E400001-B5A3-F393-E0A9-E50E24DCCA9E"
#define BLE_RX_UUID  "6E400002-B5A3-F393-E0A9-E50E24DCCA9E"
#define BLE_TX_UUID  "6E400003-B5A3-F393-E0A9-E50E24DCCA9E"

// -------------------- 3. HARDWARE & STATE OBJECTS ---------------------------
enum class CradleState : uint8_t { IDLE, SOOTHING, ALERT_ESCALATION, FAILSAFE_HALT };

DHT dht(PIN_DHT_DATA, DHT22);
RTC_DS3231 rtc;
HardwareSerial dfSerial(2);
DFRobotDFPlayerMini dfPlayer;
WebServer webServer(80);
BLECharacteristic* bleTxChar = nullptr;

CradleState state = CradleState::IDLE;
bool rtcReady = false;
bool sdReady = false;
bool dfReady = false;
bool spiffsReady = false;
bool bleConnected = false;

bool rockingRequested = false;
bool lullabyActive = false;
bool wetnessDetected = false;
bool envOutOfRange = false;
bool limitTripped = false;
bool estopTripped = false;
bool mainsPresent = true;
bool ackPending = false;
String activeAlertReason = "NONE";

float tempC = 26.0f;
float rhPct = 52.0f;
uint16_t wetnessMv = 3200;
uint8_t currentPwm = 0;

uint32_t rockStartedAt = 0;
uint32_t lastRampAt = 0;
uint32_t lastEnvAt = 0;
uint32_t lastWetAt = 0;
uint32_t lastLogAt = 0;
uint32_t lastAlertBeepAt = 0;
bool alarmPhase = false;

// -------------------- 4. HELPER UTILITIES -----------------------------------
String isoTimestamp() {
  if (rtcReady) {
    DateTime now = rtc.now();
    char buf[24];
    snprintf(buf, sizeof(buf), "%04d-%02d-%02dT%02d:%02d:%02d",
             now.year(), now.month(), now.day(), now.hour(), now.minute(), now.second());
    return String(buf);
  }
  char buf[20];
  snprintf(buf, sizeof(buf), "UP+%lus", millis() / 1000UL);
  return String(buf);
}

const char* stateName(CradleState s) {
  switch (s) {
    case CradleState::IDLE: return "IDLE";
    case CradleState::SOOTHING: return "SOOTHING";
    case CradleState::ALERT_ESCALATION: return "ALERT_ESCALATION";
    case CradleState::FAILSAFE_HALT: return "FAILSAFE_HALT";
  }
  return "UNKNOWN";
}

void logCsvEvent(const char* eventTag) {
  char line[160];
  snprintf(line, sizeof(line), "%s,%s,%s,%.1f,%.1f,%u,%d,%d,%d,%d,%s\n",
           isoTimestamp().c_str(), eventTag, stateName(state),
           tempC, rhPct, wetnessMv,
           mainsPresent ? 1 : 0, estopTripped ? 1 : 0, limitTripped ? 1 : 0, ackPending ? 1 : 0,
           activeAlertReason.c_str());

  if (sdReady) {
    File f = SD.open("/cradle_log.csv", FILE_APPEND);
    if (f) { f.print(line); f.close(); }
  }
  if (spiffsReady) {
    File f2 = SPIFFS.open("/cradle_log.csv", FILE_APPEND);
    if (f2) {
      if (f2.size() < 65536) f2.print(line);
      f2.close();
    }
  }
}

void setMotorHardware(bool relayOn, uint8_t pwmDuty) {
  digitalWrite(PIN_RELAY_K1, relayOn ? HIGH : LOW);
  uint8_t outDuty = relayOn ? pwmDuty : 0;
#if defined(ESP_ARDUINO_VERSION_MAJOR) && ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcWrite(PIN_MOTOR_PWM, outDuty);
#else
  ledcWrite(PWM_LEDC_CHANNEL, outDuty);
#endif
}

void triggerAlert(const char* reason, bool haltMotor) {
  ackPending = true;
  activeAlertReason = reason;
  if (haltMotor) {
    rockingRequested = false;
    currentPwm = 0;
    setMotorHardware(false, 0);
    state = CradleState::FAILSAFE_HALT;
  } else if (state != CradleState::FAILSAFE_HALT) {
    state = CradleState::ALERT_ESCALATION;
  }
  logCsvEvent(reason);
}

void acknowledgeAlerts() {
  if (!estopTripped && !limitTripped) {
    ackPending = false;
    wetnessDetected = false;
    envOutOfRange = false;
    activeAlertReason = "NONE";
    digitalWrite(PIN_BUZZER, LOW);
    digitalWrite(PIN_ALARM_LED, HIGH); // Active-LOW off
    state = rockingRequested ? CradleState::SOOTHING : CradleState::IDLE;
    logCsvEvent("ADULT_ACK_CLEAR");
  }
}

// -------------------- 5. SENSOR POLLING FUNCTIONS ---------------------------
void pollSafetySwitches() {
  bool estopNow = (digitalRead(PIN_ESTOP_SNS) == LOW);
  bool limitNow = (digitalRead(PIN_SW_LIMIT) == HIGH); // NC switch opens on over-travel -> pull-up HIGH
  bool mainsNow = (analogReadMilliVolts(PIN_MAINS_SNS) > 1800);

  if (estopNow && !estopTripped) {
    estopTripped = true;
    triggerAlert("ESTOP_HARD_CUTOFF", true);
  } else if (!estopNow && estopTripped) {
    estopTripped = false;
    logCsvEvent("ESTOP_RELEASED");
  }

  if (limitNow && !limitTripped) {
    limitTripped = true;
    if (state == CradleState::SOOTHING || rockingRequested) {
      triggerAlert("LIMIT_BUMPER_TRIP", true);
    }
  } else if (!limitNow && limitTripped) {
    limitTripped = false;
  }

  if (mainsNow != mainsPresent) {
    mainsPresent = mainsNow;
    logCsvEvent(mainsPresent ? "MAINS_12V_RESTORED" : "POWER_CUT_18650_BACKUP");
  }

  // Tactile buttons with falling-edge detection + 200 ms debounce (prevents hold double-toggle)
  static bool prevAckLevel = HIGH;
  static bool prevRockLevel = HIGH;
  static uint32_t lastAckMs = 0;
  static uint32_t lastRockMs = 0;

  bool ackLevel = digitalRead(PIN_SW_ACK);
  if (prevAckLevel == HIGH && ackLevel == LOW && (millis() - lastAckMs > 200)) {
    lastAckMs = millis();
    acknowledgeAlerts();
  }
  prevAckLevel = ackLevel;

  bool rockLevel = digitalRead(PIN_SW_ROCK);
  if (prevRockLevel == HIGH && rockLevel == LOW && (millis() - lastRockMs > 200)) {
    lastRockMs = millis();
    if (!estopTripped && !limitTripped) {
      rockingRequested = !rockingRequested;
      if (rockingRequested) {
        rockStartedAt = millis();
        state = ackPending ? CradleState::ALERT_ESCALATION : CradleState::SOOTHING;
        logCsvEvent("BTN_ROCK_START");
      } else {
        state = ackPending ? CradleState::ALERT_ESCALATION : CradleState::IDLE;
        logCsvEvent("BTN_ROCK_STOP");
      }
    }
  }
  prevRockLevel = rockLevel;
}

void pollWetnessGrid() {
  if (millis() - lastWetAt < WET_POLL_MS) return;
  lastWetAt = millis();

  // Pulsed 45 ms read (>= 4.5*tau for R8=100k, C3=100nF) at <=33 uA peak, 0.9% duty
  digitalWrite(PIN_WET_EXCIT, HIGH);
  delay(WET_EXCIT_SETTLE_MS);
  wetnessMv = analogReadMilliVolts(PIN_WET_ADC);
  digitalWrite(PIN_WET_EXCIT, LOW);

  if (wetnessMv < WET_THRESHOLD_MV && !wetnessDetected) {
    wetnessDetected = true;
    triggerAlert("WETNESS_DETECTED", false);
  }
}

void pollEnvironment() {
  if (millis() - lastEnvAt < ENV_POLL_MS) return;
  lastEnvAt = millis();

  float t = dht.readTemperature();
  float h = dht.readHumidity();
  if (!isnan(t) && !isnan(h)) {
    tempC = t;
    rhPct = h;
    bool out = (tempC < TEMP_MIN_C || tempC > TEMP_MAX_C || rhPct > RH_MAX_PCT);
    if (out && !envOutOfRange) {
      envOutOfRange = true;
      triggerAlert("ENV_COMFORT_ALERT", false);
    }
  }
}

// -------------------- 6. MOTOR RAMP, AUDIO & ALERT ESCALATION ---------------
void updateActuators() {
  bool canRock = rockingRequested && !estopTripped && !limitTripped &&
                 (state == CradleState::SOOTHING || state == CradleState::ALERT_ESCALATION);

  // Enforce 10-minute auto-stop safety timer (PDF Option 2/5)
  if (canRock && (millis() - rockStartedAt >= ROCK_AUTO_STOP_MS)) {
    rockingRequested = false;
    canRock = false;
    state = ackPending ? CradleState::ALERT_ESCALATION : CradleState::IDLE;
    logCsvEvent("ROCK_AUTO_STOP_10MIN");
  }

  if (millis() - lastRampAt >= RAMP_STEP_MS) {
    lastRampAt = millis();
    if (canRock && currentPwm < PWM_TARGET_DUTY) currentPwm += 3;
    else if (!canRock && currentPwm > 0) currentPwm = (currentPwm >= 6) ? currentPwm - 6 : 0;
    setMotorHardware(currentPwm > 0, currentPwm);
  }

  // Adult Supervision Escalating Local Alert (repeats until acknowledged)
  if (ackPending) {
    if (millis() - lastAlertBeepAt >= 750) {
      lastAlertBeepAt = millis();
      alarmPhase = !alarmPhase;
      digitalWrite(PIN_BUZZER, alarmPhase ? HIGH : LOW);
      digitalWrite(PIN_ALARM_LED, alarmPhase ? LOW : HIGH); // Active LOW
    }
  } else {
    digitalWrite(PIN_BUZZER, LOW);
    digitalWrite(PIN_ALARM_LED, HIGH);
  }
}

// -------------------- 7. COMMAND HANDLER (WEB + BLE) ------------------------
void handleCommand(const String& cmd) {
  if (cmd == "ROCK_ON" && !estopTripped && !limitTripped) {
    rockingRequested = true;
    rockStartedAt = millis();
    state = ackPending ? CradleState::ALERT_ESCALATION : CradleState::SOOTHING;
    logCsvEvent("REMOTE_ROCK_ON");
  } else if (cmd == "ROCK_OFF") {
    rockingRequested = false;
    state = ackPending ? CradleState::ALERT_ESCALATION : CradleState::IDLE;
    logCsvEvent("REMOTE_ROCK_OFF");
  } else if (cmd == "LULLABY_TOGGLE" && dfReady) {
    lullabyActive = !lullabyActive;
    if (lullabyActive) dfPlayer.loop(1);
    else dfPlayer.pause();
    logCsvEvent(lullabyActive ? "LULLABY_ON" : "LULLABY_OFF");
  } else if (cmd == "ACK") {
    acknowledgeAlerts();
  }
}

class BleRxCallback : public BLECharacteristicCallbacks {
  void onWrite(BLECharacteristic* pChar) override {
    String val = pChar->getValue().c_str();
    val.trim();
    if (val.length() > 0) handleCommand(val);
  }
};

String buildJsonTelemetry() {
  char buf[260];
  snprintf(buf, sizeof(buf),
           "{\"ts\":\"%s\",\"state\":\"%s\",\"pwm\":%u,\"temp\":%.1f,\"rh\":%.1f,"
           "\"wet_mv\":%u,\"wet\":%s,\"mains\":%s,\"estop\":%s,"
           "\"limit\":%s,\"ack_pending\":%s,\"alert\":\"%s\"}",
           isoTimestamp().c_str(), stateName(state), currentPwm, tempC, rhPct,
           wetnessMv, wetnessDetected ? "true" : "false",
           mainsPresent ? "true" : "false", estopTripped ? "true" : "false",
           limitTripped ? "true" : "false",
           ackPending ? "true" : "false", activeAlertReason.c_str());
  return String(buf);
}

// -------------------- 8. SETUP & NON-BLOCKING LOOP --------------------------
void setup() {
  Serial.begin(115200);

  // Fail-safe output initialization FIRST
  pinMode(PIN_RELAY_K1, OUTPUT);   digitalWrite(PIN_RELAY_K1, LOW);
  pinMode(PIN_BUZZER, OUTPUT);     digitalWrite(PIN_BUZZER, LOW);
  pinMode(PIN_ALARM_LED, OUTPUT);  digitalWrite(PIN_ALARM_LED, HIGH);
  pinMode(PIN_WET_EXCIT, OUTPUT);  digitalWrite(PIN_WET_EXCIT, LOW);

  pinMode(PIN_WET_ADC, INPUT);
  pinMode(PIN_SW_ROCK, INPUT);
  pinMode(PIN_MAINS_SNS, INPUT);
  pinMode(PIN_ESTOP_SNS, INPUT);
  pinMode(PIN_SW_ACK, INPUT_PULLUP);
  pinMode(PIN_SW_LIMIT, INPUT_PULLUP);

#if defined(ESP_ARDUINO_VERSION_MAJOR) && ESP_ARDUINO_VERSION_MAJOR >= 3
  ledcAttach(PIN_MOTOR_PWM, PWM_FREQ_HZ, PWM_RES_BITS);
  ledcWrite(PIN_MOTOR_PWM, 0);
#else
  ledcSetup(PWM_LEDC_CHANNEL, PWM_FREQ_HZ, PWM_RES_BITS);
  ledcAttachPin(PIN_MOTOR_PWM, PWM_LEDC_CHANNEL);
  ledcWrite(PWM_LEDC_CHANNEL, 0);
#endif

  Wire.begin(21, 22);
  rtcReady = rtc.begin();
  dht.begin();
  spiffsReady = SPIFFS.begin(true);
  if (spiffsReady && !SPIFFS.exists("/cradle_log.csv")) {
    File f2 = SPIFFS.open("/cradle_log.csv", FILE_WRITE);
    if (f2) { f2.println("timestamp,event,state,temp_c,rh_pct,wet_mv,mains,estop,limit_sw,ack_pending,alert"); f2.close(); }
  }

  SPI.begin(18, 19, 23, PIN_SD_CS);
  sdReady = SD.begin(PIN_SD_CS);
  if (sdReady && !SD.exists("/cradle_log.csv")) {
    File f = SD.open("/cradle_log.csv", FILE_WRITE);
    if (f) { f.println("timestamp,event,state,temp_c,rh_pct,wet_mv,mains,estop,limit_sw,ack_pending,alert"); f.close(); }
  }

  dfSerial.begin(9600, SERIAL_8N1, PIN_DF_RX, PIN_DF_TX);
  dfReady = dfPlayer.begin(dfSerial, true, false);
  if (dfReady) dfPlayer.volume(16); // Soft lullaby volume

  WiFi.mode(WIFI_AP);
  WiFi.softAP(AP_SSID, AP_PASS);
  webServer.on("/status", []() { webServer.send(200, "application/json", buildJsonTelemetry()); });
  webServer.on("/cmd", []() {
    if (webServer.hasArg("c")) handleCommand(webServer.arg("c"));
    webServer.send(200, "application/json", buildJsonTelemetry());
  });
  webServer.on("/log", []() {
    if (sdReady && SD.exists("/cradle_log.csv")) {
      File f = SD.open("/cradle_log.csv", FILE_READ);
      if (f) { webServer.streamFile(f, "text/csv"); f.close(); return; }
    }
    if (spiffsReady && SPIFFS.exists("/cradle_log.csv")) {
      File f2 = SPIFFS.open("/cradle_log.csv", FILE_READ);
      if (f2) { webServer.streamFile(f2, "text/csv"); f2.close(); return; }
    }
    webServer.send(404, "text/plain", "Log file unavailable");
  });
  webServer.begin();

  BLEDevice::init("SmartCradle_C4");
  BLEServer* pServer = BLEDevice::createServer();
  BLEService* pSvc = pServer->createService(BLE_SVC_UUID);
  bleTxChar = pSvc->createCharacteristic(BLE_TX_UUID, BLECharacteristic::PROPERTY_NOTIFY);
  bleTxChar->addDescriptor(new BLE2902());
  BLECharacteristic* bleRx = pSvc->createCharacteristic(BLE_RX_UUID, BLECharacteristic::PROPERTY_WRITE);
  bleRx->setCallbacks(new BleRxCallback());
  pSvc->start();
  BLEDevice::startAdvertising();

  logCsvEvent("BOOT_READY");
}

void loop() {
  pollSafetySwitches();
  pollWetnessGrid();
  pollEnvironment();
  updateActuators();
  webServer.handleClient();

  if (millis() - lastLogAt >= LOG_INTERVAL_MS) {
    lastLogAt = millis();
    logCsvEvent("PERIODIC_TELEMETRY");
    if (bleTxChar) {
      String j = buildJsonTelemetry();
      bleTxChar->setValue(j.c_str());
      bleTxChar->notify();
    }
  }
}
