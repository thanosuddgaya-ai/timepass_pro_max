# Smart Cradle System — Master Engineering Design Specification

> **Source Traceability:** Compiled via **MarkItDown** (`convert_to_markdown`) from `source_data.csv` and integrated with all 7 pages of *Smart Cradle: Problem Statement Options (Course: Engineering Exploration)*. No attachment data has been omitted.

---

## 1. Need Statements & Consolidated Problem Definition

### 1.1 Need Statement (Spreadsheet Data)
> Parents and caregivers require a budget-friendly, automated smart cradle system built with low-cost, readily available materials that soothes and monitors the baby, ensures safety, and offers remote control affordably.

### 1.2 Need Statement (Engineering Exploration PDF — Page 1)
> Parents and caregivers require a cradle system that provides controlled rocking and alerts caregivers to relevant changes in an infant's condition while maintaining safe sleep conditions and ensuring that adult supervision is not replaced.

### 1.3 What the Need Statement Asks For (PDF — Page 1)
| Requirement | Definition |
| :--- | :--- |
| **Controlled rocking** | Gentle, adjustable, limited motion that the caregiver can start, limit and stop |
| **Alerts to relevant changes** | Tell the caregiver when something needs attention (crying, waking, temperature or wetness) |
| **Safe sleep conditions** | Flat, firm, stable surface; no loose items; no entrapment, tip-over or electrical hazards |
| **Adult supervision not replaced** | The product only assists. An adult must stay in the loop, so alerts need acknowledgement and failures must be safe |

### 1.4 Four Problem Statement Formulations (Spreadsheet Data)
1. **Focus — Core Automation:** Making a budget-friendly automated smart cradle using economical, locally sourced materials that performs soothing, moisture/wetness monitoring, remote control, and safety assurance without continuous manual rocking.
2. **Focus — Quantitative Constraints:** Create a compact, budget-friendly smart cradle (<₹4,500) weighing under 15 kg using mild steel, plywood, and cotton fabric which consumes <25 W, has 4–6 hours of battery backup, and makes minimal noise (<40 dB).
3. **Focus — Functions & Safety:** Make a cost-effective smart cradle which rocks automatically and is controlled via smartphone or push button remotely. It should detect moisture and wetness with instant alerts and ensure collision safety with emergency motor stop.
4. **Consolidated Problem Statement:** Create a budget-friendly automated smart cradle built from economical mild steel, plywood, cotton fabric, and off-the-shelf electronics that soothes the baby with gentle rocking and lullabies, monitors moisture and wetness with instant alerts, and logs sensor data offline. It should weigh under 15 kg, consume <25 W, ensure collision, electrical, and mechanical safety with emergency motor stop while making <40 dB of sound, helping parents care for their baby affordably.

---

## 2. Requirements Discovery Matrix (28 Questions & Answers)

| # | Question | Answer | Objective | Constraint | Function |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | What are the exact core tasks of the smart cradle ? | Soothe baby, monitor baby, control cradle, and ensure safety affordably | Yes | — | — |
| 2 | What specific soothing actions must the cradle perform ? | Automatic rocking and lullaby player | — | — | Yes |
| 3 | Will this cradle work without any person rocking it manually ? | Yes | — | — | Yes |
| 4 | Which actions must happen automatically and which actions must be operated manually? | Rocking, sensing, and alerts are automatic; placing the baby and washing cotton bedding are manual | — | — | Yes |
| 5 | What sub-functions are needed to support those tasks? | Sensing, communication, control, and data management | — | — | Yes |
| 6 | How does the cradle rock the baby automatically at low cost? | Geared DC motor with mild-steel/plywood crank-rocker linkage | — | — | Yes |
| 7 | How does the cradle soothe the baby without disturbing sleep? | Low-noise geared/BLDC motor and budget DFPlayer Mini MP3 lullaby module | Yes | — | — |
| 8 | How smooth should the rocking motion be for the infant? | Gentle motion via low-cost PWM speed control | Yes | — | — |
| 9 | How can the cradle detect diaper wetness or sweating affordably? | Low-cost DHT11/DHT22 moisture sensor and copper-tape/stainless-thread wetness grid | — | — | Yes |
| 10 | How does the caregiver know immediately when wetness is detected ? | Instant alert via piezo buzzer, LED, and mobile notification | — | — | Yes |
| 11 | Can this cradle fit easily inside a standard bedroom or nursery? | Compact design using standard plywood/CRCA steel sections | — | Yes | — |
| 12 | Can parents operate the cradle from another room? | Smartphone control and remote communication via ESP32 Wi-Fi/BLE | — | — | Yes |
| 13 | How does the caregiver start, stop, or adjust the cradle angle? | Rocking ON/OFF push button/app and manual pin-lock or lead-screw repositioning | — | — | Yes |
| 14 | What materials should be used for the cradle frame and basket? | Budget-friendly powder-coated CRCA mild steel frame, marine plywood base, and breathable cotton fabric | — | Yes | — |
| 15 | What is the target total material & manufacturing budget? | Under ₹4,500 ($55) using off-the-shelf components | — | Yes | — |
| 16 | How long should the cradle run on backup battery during a power cut? | 4–6 hours using rechargeable 18650 Li-ion pack | — | Yes | — |
| 17 | How much electrical power does the cradle consume? | Less than 25 W (12V DC low-voltage supply) | — | Yes | — |
| 18 | How does the cradle avoid hitting nearby walls, pets, or people? | Budget HC-SR04 ultrasonic sensor and mechanical limit switches | — | — | Yes |
| 19 | How is the baby protected from electrical hazards? | Electrical safety (12V DC adapter, glass fuse, PVC-insulated wiring, ABS enclosure) | Yes | — | — |
| 20 | How stable must the cradle frame be while rocking? | Mechanical stability (wide CRCA mild-steel A-frame with PVC anti-slip caps) | Yes | — | — |
| 21 | What if there is need of emergency halt? | Emergency motor stop via relay cutoff and tactile E-stop switch | — | — | Yes |
| 22 | Is the cradle easy for parents to use and control ? | Simple smartphone app and tactile push-button controls | Yes | — | — |
| 23 | How easy is it to carry or move the cradle between rooms? | Compact, foldable/knock-down lightweight frame | Yes | — | — |
| 24 | How heavy can the cradle be? | Under 15 kg | — | Yes | — |
| 25 | Is the cradle easy to clean and repair? | Modular design with washable cotton mattress cover and standard fasteners | Yes | — | — |
| 26 | How quiet must the motor be during operation? | Under 40 dB | — | Yes | — |
| 27 | How does the cradle log baby sleep and wetness records? | Sensor data collection and event history on ESP32 flash / MicroSD | — | — | Yes |
| 28 | What happens to recorded data if Wi-Fi disconnects? | Offline data storage in onboard SPI flash / MicroSD module | — | — | Yes |

*(Note: In the original CSV, Q19 is flagged under Objective = Yes, though electrical safety also functions as a mandatory constraint per PDF Page 7.)*

---

## 3. Objectives, Constraints, and Functional Decomposition

### 3.1 Objectives (7)
1. Soothe and monitor baby automatically
2. Budget-friendly material selection and low manufacturing cost
3. Gentle motion and low-noise motor operation
4. Mechanical stability using economical steel/plywood frame
5. Easy to handle, assemble, and control
6. Compact and lightweight knock-down structure
7. Modular design with washable cotton mattress pad

### 3.2 Constraints (7)
1. Budget-friendly materials (CRCA mild steel, plywood, cotton fabric, off-the-shelf sensors) under ₹4,500
2. Compact knock-down design
3. Battery backup should last for 4–6 hours (18650 Li-ion pack)
4. Power consumption should be less than 25 W (12V DC isolated supply)
5. Weight should be less than 15 kg
6. Motor should make sound less than 40 dB
7. Offline data storage during network loss

### 3.3 Functions (6 Groups, 19 Subfunctions)
1. **Soothe Baby:** Automatic Rocking, Low-Noise Motor, Lullaby Player
2. **Monitor Baby:** Moisture Detection, Wetness Detection, Instant Alert
3. **Control Cradle:** Smartphone Control, Rocking ON/OFF, Cradle Repositioning
4. **Ensure Safety:** Collision Safety, Electrical Safety, Mechanical Stability, Gentle Motion, Emergency Motor Stop
5. **Communication:** Remote Communication, Notification
6. **Data Management:** Sensor Data Collection, Offline Data Storage, Event History

---

## 4. Activity 3 — Morphological Chart (Budget-Friendly Materials & Components)

| Sr. | Subfunction | Means 1 (Ultra-Budget) | Means 2 (Recommended Budget) | Means 3 (Mid-Budget) | Means 4 (Alternative) |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | **Soothe Baby** | | | | |
| i | Automatic Rocking | Mild-steel (MS) crank-rocker + nylon bushings | Plywood/MS rocker arm + 608ZZ skate bearings | Belt-driven wooden pendulum swing | PVC-pipe linkage + rubber grommets |
| ii | Low-Noise Motor | 12V DC Johnson geared motor + rubber mount | 12V worm-gear DC motor (quiet, high torque) | NEMA 17 stepper + A4988/TMC2208 driver | Repurposed wiper/printer DC gear motor |
| iii | Lullaby Player | Passive piezo buzzer melody circuit | DFPlayer Mini MP3 + 3W 4Ω speaker | PAM8403 mini amp + phone aux input | ISD1820 voice/lullaby playback module |
| **2** | **Monitor Baby** | | | | |
| i | Moisture Detection | DHT11 digital humidity sensor | DHT22 / AM2302 humidity sensor | YL-69 resistive moisture probe | Capacitive soil/pad moisture sensor |
| ii | Wetness Detection | Adhesive copper-foil tape grid on PVC sheet | Conductive stainless-steel thread stitched in cotton | DIY aluminum-foil + cotton cloth pad | Rain/water-drop PCB sensor module |
| iii | Instant Alert | 5V active piezo buzzer | 5V piezo buzzer + 5mm RGB LED | Buzzer + ESP32 mobile push alert | Vibration coin motor + LED indicator |
| **3** | **Control Cradle** | | | | |
| i | Smartphone Control | HC-05 Bluetooth SPP module + free app | ESP32 built-in Wi-Fi + BLE mobile app | ESP8266 NodeMCU local web page UI | 433 MHz RF 4-channel keyfob remote |
| ii | Rocking ON/OFF | SPST rocker switch | Tactile push button + app toggle | TTP223 capacitive touch module | 3-position toggle switch (Off/Low/Med) |
| iii | Cradle Repositioning | Manual wooden/MS notched tilt bar | M8 threaded steel rod + hand crank knob | High-torque MG996R metal-gear servo | 12V mini lead-screw geared motor |
| **4** | **Ensure Safety** | | | | |
| i | Collision Safety | Mechanical micro-limit bumper switches | HC-SR04 ultrasonic distance sensor | IR obstacle avoidance sensor module | Foam-padded MDF bumper guard |
| ii | Electrical Safety | 12V 2A SMPS adapter + inline glass fuse | 12V SMPS + LM2596 buck + polyfuse + ABS box | 3S 18650 Li-ion pack + BMS protection board | 12V wall adapter + heat-shrink PVC sleeving |
| iii | Mechanical Stability | Seasoned pinewood A-frame + rubber feet | Powder-coated CRCA mild-steel tube A-frame | 12mm commercial plywood + MS corner brackets | Heavy-duty UPVC Schedule-40 pipe frame |
| iv | Gentle Motion | NE555 PWM DC motor speed regulator | L298N / IRF540N MOSFET soft-start PWM | ESP32 smooth ramp-up PWM control | Mechanical counterweight + fixed crank throw |
| v | Emergency Motor Stop | NC latching mushroom/push cutoff switch | 5V 1-channel relay cutoff + E-stop button | ACS712 current sensor + relay trip | Resettable PTC fuse + power toggle |
| **5** | **Communication** | | | | |
| i | Remote Communication | HC-05 Bluetooth (short-range indoor) | ESP32 dual-mode Wi-Fi + BLE | ESP8266 Wi-Fi module | NRF24L01 2.4 GHz RF transceiver |
| ii | Notification | Local buzzer + LED status alert | Free Blynk / Telegram Wi-Fi push alert | Bluetooth serial app pop-up alert | Local Wi-Fi web-page alarm banner |
| **6** | **Data Management** | | | | |
| i | Sensor Data Collection | Arduino Nano / ESP32 ADC polling | ESP32 periodic polling + DS3231 RTC | Interrupt-triggered event sampling | Manual on-demand app sensor read |
| ii | Offline Data Storage | AT24C32 I2C EEPROM module | ESP32 SPIFFS flash + MicroSD card module | Internal MCU EEPROM (1 KB) | RAM circular buffer (volatile) |
| iii | Event History | CSV log file saved on MicroSD card | Timestamped CSV/JSON log synced to phone | Last-20-events ring log in EEPROM | Free Google Sheets / Telegram log |

---

## 5. Concept Generation Matrix (5 Budget-Tier Concepts)

| # | Subfunction | Concept 1 (Wood + BLE) | Concept 2 (UPVC Basic) | Concept 3 (Stepper Mid) | Concept 4 (MS + ESP32 Best Budget) | Concept 5 (Plywood + Wi-Fi) |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Automatic Rocking | Belt-driven wooden pendulum | PVC-pipe linkage + grommets | MS crank-rocker + bushings | Plywood/MS rocker + 608ZZ bearings | Plywood/MS rocker + 608ZZ bearings |
| 2 | Low-Noise Motor | 12V Johnson DC geared motor | Repurposed wiper DC motor | NEMA 17 + TMC2208 silent driver | 12V worm-gear DC motor + rubber mount | 12V worm-gear DC motor + rubber mount |
| 3 | Lullaby Player | PAM8403 amp + phone aux | Passive piezo buzzer melody | ISD1820 voice playback module | DFPlayer Mini MP3 + 3W 4Ω speaker | DFPlayer Mini MP3 + 3W 4Ω speaker |
| 4 | Moisture Detection | DHT11 digital sensor | YL-69 resistive probe | Capacitive moisture sensor | DHT22 / AM2302 humidity sensor | DHT11 digital sensor |
| 5 | Wetness Detection | DIY aluminum-foil cotton pad | Rain/water-drop PCB sensor | Adhesive copper-foil tape grid | Conductive stainless thread in cotton | Adhesive copper-foil tape grid |
| 6 | Instant Alert | 5V piezo buzzer + RGB LED | 5V active piezo buzzer | Vibration motor + LED | Buzzer + ESP32 mobile push alert | Buzzer + ESP32 mobile push alert |
| 7 | Smartphone Control | HC-05 Bluetooth + free app | 433 MHz RF keyfob remote | ESP8266 local web page UI | ESP32 Wi-Fi + BLE mobile app | ESP8266 local web page UI |
| 8 | Rocking ON/OFF | Tactile push button + app | SPST rocker switch | TTP223 capacitive touch | Tactile push button + app toggle | Tactile push button + app toggle |
| 9 | Cradle Repositioning | Manual wooden notched bar | Manual wooden notched bar | MG996R metal-gear servo | M8 threaded steel rod + hand knob | Manual wooden notched bar |
| 10 | Collision Safety | IR obstacle sensor module | Micro-limit bumper switches | HC-SR04 ultrasonic sensor | HC-SR04 ultrasonic + bumper switch | HC-SR04 ultrasonic sensor |
| 11 | Electrical Safety | 12V SMPS + inline glass fuse | 12V adapter + PVC sleeving | 3S 18650 Li-ion + BMS board | 12V SMPS + buck + polyfuse + ABS box | 12V SMPS + buck + polyfuse + ABS box |
| 12 | Mechanical Stability | Seasoned pinewood A-frame | Heavy-duty UPVC pipe frame | 12mm plywood + MS brackets | Powder-coated CRCA MS tube A-frame | 12mm plywood + MS brackets |
| 13 | Gentle Motion | NE555 PWM speed regulator | Fixed crank throw + counterweight | L298N soft-start PWM | ESP32 smooth ramp-up PWM control | ESP32 smooth ramp-up PWM control |
| 14 | Emergency Motor Stop | NC push cutoff switch | Resettable PTC fuse + toggle | ACS712 current sensor + relay | 5V relay cutoff + tactile E-stop | 5V relay cutoff + tactile E-stop |
| 15 | Remote Communication | HC-05 Bluetooth module | NRF24L01 2.4 GHz RF | ESP8266 Wi-Fi module | ESP32 dual-mode Wi-Fi + BLE | ESP8266 Wi-Fi module |
| 16 | Notification | Bluetooth app pop-up alert | Local buzzer + LED alert | Local Wi-Fi web banner | Free Blynk / Telegram push alert | Free Blynk / Telegram push alert |
| 17 | Sensor Data Collection | Arduino Nano ADC polling | Manual app sensor read | Interrupt-triggered sampling | ESP32 periodic polling + DS3231 RTC | ESP32 periodic polling |
| 18 | Offline Data Storage | Internal MCU EEPROM (1 KB) | RAM circular buffer | AT24C32 I2C EEPROM module | ESP32 SPIFFS + MicroSD card module | ESP32 SPIFFS flash |
| 19 | Event History | Last-20-events EEPROM log | No persistent history | CSV log on MicroSD card | Timestamped CSV synced to phone | Free Google Sheets / Telegram log |

---

## 6. Concept Selection Matrix (Weighted Pugh Evaluation)

> Scoring convention: `0` = Same as Datum (Concept 2), `+` = +1 × Weight, `++` = +2 × Weight, `-` = −1 × Weight.

| # | Selection Criteria | Weight | Concept 1 | Concept 2 (Datum) | Concept 3 | Concept 4 | Concept 5 |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | Low material & BOM cost (Budget-friendliness) | 9 | + (+9) | 0 | − (−9) | + (+9) | ++ (+18) |
| 2 | Local material availability & easy fabrication | 8 | + (+8) | 0 | 0 (0) | ++ (+16) | + (+8) |
| 3 | Infant safety (Collision, Electrical, E-stop) | 9 | + (+9) | 0 | + (+9) | ++ (+18) | + (+9) |
| 4 | Low acoustic noise (< 40 dB rocking) | 7 | 0 (0) | 0 | + (+7) | ++ (+14) | + (+7) |
| 5 | Mechanical stability & durability | 7 | + (+7) | 0 | + (+7) | ++ (+14) | + (+7) |
| 6 | Wetness & moisture detection reliability | 7 | 0 (0) | 0 | + (+7) | ++ (+14) | + (+7) |
| 7 | Ease of maintenance & washable bedding | 6 | + (+6) | 0 | 0 (0) | + (+6) | + (+6) |
| 8 | Remote connectivity & offline logging | 6 | + (+6) | 0 | + (+6) | ++ (+12) | + (+6) |
| 9 | Battery backup life & low power (< 25 W) | 5 | 0 (0) | 0 | − (−5) | + (+5) | + (+5) |
| | **Total Positive Score (Weighted / Unweighted)** | **64 max W** | **+45** (+6) | **0** (0) | **+36** (+5) | **+108** (+15) | **+73** (+10) |
| | **Total Negative Score (Weighted / Unweighted)** | — | **0** (0) | **0** (0) | **−14** (−2) | **0** (0) | **0** (0) |
| | **Net Total Score (Weighted / Unweighted)** | — | **+45** (+6) | **0** (0) | **+22** (+3) | **+108 (+15) ★** | **+73** (+10) |

**Selection Result:** **Concept 4 (MS + ESP32 Best Budget)** wins decisively (#1) with **+108 weighted score** (+15 unweighted, 9/9 positive criteria, 0 negatives).

---

## 7. Bill of Materials — Concept 4 (Budget Target ≤ ₹4,500)

| Sr. No. | Subsystem / Function | Selected Budget Material / Part | Specification / Grade | Qty | Unit Cost (₹) | Total Cost (₹) |
| :-: | :--- | :--- | :--- | :-: | --: | --: |
| 1 | Frame & Mechanical Stability | CRCA Mild-Steel Square/Round Tubes | 18-gauge powder-coated MS + rubber feet | 1 | 650 | 650 |
| 2 | Cradle Basket & Bedding | 12mm Commercial Plywood + Cotton Fabric | Washable quilted cotton liner + foam pad | 1 | 550 | 550 |
| 3 | Automatic Rocking Drive | 12V Worm-Gear DC Motor + 608ZZ Bearings | 30 RPM high-torque quiet motor + MS crank | 1 | 480 | 480 |
| 4 | Lullaby Player | DFPlayer Mini MP3 Module + 3W 4Ω Speaker | MicroSD audio playback, low power | 1 | 220 | 220 |
| 5 | Moisture & Wetness Sensing | DHT22 Sensor + Stainless Conductive Thread | Stitched under-sheet grid + humidity probe | 1 | 260 | 260 |
| 6 | Controller & Communication | ESP32 DevKit V1 (Wi-Fi + BLE) | Dual-core MCU with built-in wireless | 1 | 420 | 420 |
| 7 | Collision & Emergency Stop | HC-SR04 Ultrasonic + 5V Relay + E-Stop | Obstacle cutoff + tactile emergency switch | 1 | 210 | 210 |
| 8 | Data Storage & RTC | MicroSD Card Module + DS3231 RTC | Offline CSV event history logging | 1 | 190 | 190 |
| 9 | Power & Electrical Safety | 12V 2A SMPS + LM2596 Buck + 3S 18650 Pack | Includes BMS, glass fuse & ABS enclosure | 1 | 680 | 680 |
| 10 | Repositioning & Fasteners | M8 Threaded Steel Rod, Knob, Bolts & Wiring | Standard hardware, heat-shrink & piezo buzzer | 1 | 240 | 240 |
| | **Total Estimated Material Cost (Budget Target ≤ ₹4,500)** | | | **10** | — | **₹3,900** |

*Headroom under ₹4,500 target:* **₹600 (13.3% contingency buffer)** for local welding/hardware consumables, SD card, and mechanical hardware stops.

---

## 8. Engineering Exploration PDF — All 5 Problem Statement Options & Safety Rules

### 8.1 Quick Comparison (PDF Page 1)
| Option | Covers | Complexity | Testing | Build time |
| :--- | :--- | :--- | :--- | :--- |
| **1. Controlled rocking** | Rocking only | Low | Easy | Short |
| **2. Cry-responsive + alert** | Rocking + alert | Medium | Medium | Medium |
| **3. Condition monitoring** | Alerts only | Low | Easy | Short |
| **4. Wake-up / activity alert** | Alerts only | Medium | Hard (dummy rig) | Medium |
| **5. Integrated + supervision loop** | Full need | High | Hard | Long |

*PDF Guidance:* Option 2 covers rocking, alerts and supervision in a realistic scope. Choose Option 5 only if your group has the time and skills, or build a core version of it first. Options 1, 3 and 4 each cover only part of the need, so combine them if you pick one of those. Note: the exact ranges and numbers in the metrics are suggested starting points. Your group should confirm targets with your instructor and any applicable safety standard.

### 8.2 Option 1 — Controlled-Rocking Cradle (Page 2)
- **Focus:** The rocking mechanism itself
- **Problem statement:** Design an automatic gentle-rocking cradle with adjustable, limited motion that enables parents and caregivers to soothe an infant with controlled, repeatable rocking under home nursery conditions (indoor, quiet, night use), with key metrics of rocking frequency and amplitude accuracy, noise level and stop response time, within constraints of safe-sleep requirements (flat, stable sleep surface), low-voltage electrical safety, pinch-point protection and a caregiver stop/override that always works.
- **Breakdown:** Product/system: Cradle with motor or actuator, motion controller, speed and amplitude settings, stop button | Target user: Parents and caregivers of newborn infants | Action/goal: Provide gentle, controlled rocking that the caregiver can set, limit and stop instantly | Environment: Home nursery or bedroom, indoors, night use (quiet, low light), normal room temperature, adult nearby | Key metrics: Rocking frequency range and accuracy, maximum amplitude (angle) limit, noise at 1 m, time to stop after command, battery life or power use | Constraints: Flat sleep surface, tip-over stability, low voltage only, enclosed moving parts, quiet motor, low cost.
- **Advantages:** Simplest to build and test. Metrics are easy to measure (frequency, angle, noise). Lowest software risk.
- **Drawbacks:** Covers only part of the need: no alerts, so it does not address "alert caregivers" yet. Needs an alert add-on to fully match the need statement.
- **How to measure and test:** Phone video or IMU sensor for rocking angle and frequency; sound level meter app for noise; stopwatch or logged timestamps for stop time.
- **Safety note:** Motion must stay gentle and limited by hardware stops, not only by software. Power loss or a fault should leave the cradle still and stable.

### 8.3 Option 2 — Cry-Responsive Rocking with Caregiver Alert (Page 3)
- **Focus:** Balanced scope: rocking + alert + supervision
- **Problem statement:** Design a cry-responsive cradle that enables parents and caregivers to receive a timely alert when an infant cries persistently, while gentle, time-limited rocking starts automatically, under home nursery conditions (indoor, night use, noisy household sounds), with key metrics of cry-detection accuracy, false-alarm rate, alert delay and rocking time limit, within constraints of safe-sleep requirements, local audio processing for privacy, and keeping an adult in the loop at all times.
- **Breakdown:** Product/system: Cradle with microphone, cry-detection algorithm, limited-time rocking and a caregiver alert (phone or buzzer) | Target user: Parents and caregivers, including at night | Action/goal: Detect crying, start gentle rocking for a limited time, and alert the caregiver if crying continues | Environment: Home nursery or bedroom, indoors, night use (quiet, low light), normal room temperature, adult nearby, with background noise from TV, fans, talking | Key metrics: Cry-detection accuracy (true positive rate), false alarms per night, alert delay (seconds), rocking auto-stop time, battery life | Constraints: Privacy (audio processed on the device, nothing stored), noise rejection, flat stable surface, low voltage, alert must reach an adult.
- **Advantages:** Matches all parts of the need: controlled rocking, alert, and supervision. Uses a clear, testable detection task. Good mix of mechanical and electronic design.
- **Drawbacks:** Cry detection needs test audio and tuning. False alarms or missed cries must be measured honestly. Medium build time.
- **How to measure and test:** Play recorded infant cries and household sounds at set volumes; count detections and false alarms; log timestamps to get alert delay.
- **Safety note:** Rocking is a convenience feature, not a substitute for a caregiver. Rocking stops after a set time and the alert continues until an adult acknowledges it.

### 8.4 Option 3 — Sleep-Space Condition Monitoring Cradle (Page 4)
- **Focus:** Environment and wetness alerts
- **Problem statement:** Design a sleep-space monitoring cradle that enables parents and caregivers to be alerted when temperature, humidity or wetness leave comfortable limits while keeping the sleep area clear and safe, under home nursery conditions (indoor, night use), with key metrics of sensor accuracy, alert delay and false alerts per night, within constraints of no loose items or cords in the sleep area, non-toxic materials, and clear wording that the device is not a medical monitor.
- **Breakdown:** Product/system: Cradle with temperature, humidity and wetness sensors, microcontroller, alert output | Target user: Parents and caregivers | Action/goal: Notify caregivers when the sleeping conditions change in a way that needs attention | Environment: Home nursery or bedroom, indoors, night use (quiet, low light), normal room temperature, adult nearby | Key metrics: Temperature accuracy (for example +/- 0.5 C), humidity accuracy, wetness detection time, alert delay, false alerts per night, battery life | Constraints: Sensors outside the sleep surface or fully covered, no cords reachable, non-toxic and washable materials, low voltage, low cost.
- **Advantages:** Easy to test with simple instruments. Low risk and low cost. Clear, measurable alerts.
- **Drawbacks:** No rocking, so it covers only part of the need unless combined with Option 1. Wetness sensing next to the infant needs careful, safe design.
- **How to measure and test:** Compare sensor readings with a reference thermometer and hygrometer; time alert delay with a stopwatch; test false alerts over a full night.
- **Safety note:** Keep sensors and wiring away from the infant. State clearly that alerts are for comfort and attention, not for diagnosing any condition.

### 8.5 Option 4 — Wake-Up and Activity Alert Cradle (Page 5)
- **Focus:** Knowing when the infant needs attention
- **Problem statement:** Design a wake-up and activity alert cradle that enables parents and caregivers to be notified when an infant wakes or becomes restless without placing devices on the infant, under home nursery conditions (indoor, night use), with key metrics of wake-detection rate, alert delay and false alerts per night, within constraints of a flat firm sleep surface, no wearables or loose items, and clear wording that the device does not replace adult supervision and is not a breathing or health monitor.
- **Breakdown:** Product/system: Cradle with a vibration, load or motion sensor under the mattress and an alert unit | Target user: Parents and caregivers | Action/goal: Detect waking or restless movement and alert the caregiver | Environment: Home nursery or bedroom, indoors, night use (quiet, low light), normal room temperature, adult nearby | Key metrics: Wake-detection rate, alert delay, false alerts per night, sensitivity range, battery life | Constraints: Non-contact sensing only, flat firm surface, no added soft items, low voltage, must not be marketed as a medical device.
- **Advantages:** Sensing is hidden under the mattress, so nothing is added to the sleep area. Useful and testable. Good signal-processing content.
- **Drawbacks:** Hard to test with a real infant, so a doll or weighted test dummy with a motion rig may be needed. Risk of overclaiming what the sensor can detect.
- **How to measure and test:** Use a test dummy on a motion rig to simulate waking movements; log detections and false alerts; time alert delay.
- **Safety note:** Never describe the sensor as detecting breathing or preventing any medical risk. Alerts tell an adult to check on the infant, nothing more.

### 8.6 Option 5 — Integrated Smart Cradle with Supervision Loop (Page 6)
- **Focus:** Most complete, most ambitious
- **Problem statement:** Design an integrated smart cradle that enables parents and caregivers to soothe an infant with limited rocking and receive escalating alerts on crying, waking or changes in sleep-space conditions, under home nursery conditions (indoor, night use), with key metrics of alert delivery time, acknowledgement rate, false alarms per night and fail-safe stop time, within constraints of safe-sleep requirements, a fail-safe design (rocking stops on power or connection loss) and a rule that an adult must acknowledge alerts, so supervision is never replaced.
- **Breakdown:** Product/system: Cradle combining limited rocking, cry or wake detection, condition sensors, and an escalating alert with acknowledgement | Target user: Parents and caregivers | Action/goal: Soothe the infant, alert an adult about relevant changes, and keep an adult in the loop | Environment: Home nursery or bedroom, indoors, night use (quiet, low light), normal room temperature, adult nearby | Key metrics: Alert delivery time, acknowledgement rate, false alarms per night, fail-safe stop time, rocking amplitude limit, battery life | Constraints: Safe-sleep rules, fail-safe behaviour on power or connection loss, privacy, low voltage, higher cost, longer build and test time.
- **Advantages:** Matches the full need statement, including "does not replace adult supervision". Strong systems-engineering story. Fail-safe and escalation design shows maturity.
- **Drawbacks:** Most complex and most to test. Risk of running out of time. Needs a clear core version first and extras only if time allows.
- **How to measure and test:** Fault tests (cut power, drop connection) with stop time logged; alert timing from event to acknowledgement; full-night false alarm count.
- **Safety note:** If anything fails, the cradle should become still and stable and the alert should still sound locally. Alerts repeat until an adult confirms.

### 8.7 Safety Rules for Every Option & Decision Notes (Page 7)
- **Design rules:**
  1. **Flat, firm sleep surface.** No incline and no soft or loose items added to the sleep area.
  2. **Stable and tip-resistant.** Rocking must be limited by hardware stops and must not risk tipping.
  3. **No entrapment or pinch points.** Moving parts are enclosed; gaps and openings are checked.
  4. **Electrical safety.** Use low voltage, keep wiring out of reach and insulated, and keep any battery compartment secured.
  5. **Fail-safe behaviour.** If power, sensor or connection fails, the cradle should stop in a stable state and the caregiver should still be alerted locally.
  6. **Privacy.** If a microphone is used, process audio on the device and avoid storing recordings.
- **Wording rules for the problem statement:**
  1. Do not claim the product detects or prevents medical conditions, breathing problems or SIDS.
  2. State that alerts ask an adult to check on the infant. They never replace supervision.
  3. Describe alerts as being about "relevant changes" such as crying, waking, temperature or wetness.
  4. Test with dolls, dummies or recordings. Do not test with a real infant.
- **Standards to look up:**
  - US CPSC mandatory standard **16 CFR Part 1218** (incorporates **ASTM F2194** for bassinets and cradles) and **16 CFR Part 1236** (infant sleep products). Outside the US, verify applicable local standards with the course instructor before using numeric thresholds.

---

## 9. Integrated Engineering Plan & Safety Reconciliation (Concept 4 + Option 5 Core-First)

1. **Selected Architecture:** **Concept 4 (Stationary CRCA Mild-Steel A-Frame + 4 mm Frosted PMMA Basket [reconciled from 12mm plywood for 1×1×1 ft scale] + ESP32 + 12V Worm-Gear Motor + DHT22 + Conductive Stainless Thread + DFPlayer Mini + DS3231/MicroSD; HC-SR04 removed because base is stationary)** implementing **Option 5's Supervision Loop** via a **phased core-first build** (Option 1 mechanical safety core + Option 3 condition/wetness monitoring + Option 5 escalating alert & acknowledgement, with optional Option 2 on-device cry microphone module).
2. **Design Reconciliation (CSV vs. PDF Page 7 Rules):**
   - *Flat Sleep Surface Rule:* While the CSV includes "Cradle Repositioning (M8 threaded steel rod + hand crank knob)", during infant sleep the M6/M8 mechanism **must lock the sleep surface strictly flat (0° incline)** and be used only for floor-leveling or knock-down transport locking.
   - *Firm Bedding Rule:* The washable cotton liner and foam pad must be firm, tautly fitted, and free of loose items/pillows; the conductive stainless-thread wetness grid is stitched beneath a waterproof-breathable barrier and all DHT22/wiring paths are routed outside the infant reach inside insulated channels.
   - *Mechanical Hardware Stops:* Crank-rocker travel is bounded by physical steel/rubber end-stops limiting swing angle to **±6°** (operational Scotch-yoke `±4.6°`) and enclosed behind smoked PMMA guards to prevent pinch points; `HC-SR04` collision radar is omitted because the outer CRCA A-frame rests stationary on non-slip pads.
   - *Fail-Safe Supervision Loop:* All alerts (wetness, temp/humidity out of range, bumper limit trip, or fault) require explicit adult acknowledgement via tactile button or app; unacknowledged alerts escalate and repeat locally via buzzer/LED even if Wi-Fi drops. Power or connection loss opens the 5V relay cutoff so rocking stops safely.
3. **Power & Mass Budget (1×1×1 ft Stationary Build):**
   - Peak consumption: `7.13 W` typical / `15.15 W` peak (`12V` worm-gear motor under light load + ESP32 + DFPlayer + sensors) — safely under the **25 W** limit.
   - Backup runtime: 3S 18650 Li-ion pack with BMS (`28.86 Wh`, `~25 Wh` usable) delivers **4–6 hours** of continuous monitoring and intermittent soothing cycles.
   - Verified 1×1×1 ft CAD assembly mass: **2.595 kg** (`294.0 × 276.0 × 293.0 mm`, `99` parts, `0` clashes) — well under the **15 kg** constraint.
4. **Decision Notes Plan:**
   - **Chosen option:** Concept 4 (MS + ESP32 Best Budget) mapped to Option 5 (Core-First: Option 1 + Option 3 + Supervision Loop; optional Option 2 cry add-on).
   - **Agreed by:** Design & Engineering Exploration Team + Course Instructor (pending final sign-off).
   - **Target values to confirm:** Max rocking angle (hardware stop limit per ASTM F2194 / 16 CFR 1218), rocking frequency (Hz/RPM), comfort temp/RH thresholds, alert delay (s), auto-stop timer (min), fail-safe stop time (s).
   - **Next steps / owner:** (1) Finalize CAD & hardware angle stops; (2) Fabricate CRCA A-frame & knock-down joints; (3) Bench-test electronics & fail-safe relay cutoff; (4) Run dummy/audio verification tests (no real infant).


---

## 10. Verified 1×1×1 ft 3D CAD, 3D ESP32 Circuit & Firmware (`SC-C4-ELEC-01`)

### 10.1 `text-to-cad` (`cad 0.11.30`) Verified 3D Mechanical & Circuit Summary
- **1×1×1 ft Cradle Bounds (`smart_cradle_1ft`):** `294.0 × 276.0 × 293.0 mm` (`≤ 304.8 mm` `1×1×1 ft` stationary constraint, `99` parts, `1 RevoluteJoint` `rock_pivot` limited by physical `±6°` bumpers, operational `±4.6°` Scotch-yoke drive, `soothe_cycle` animation).
- **Verified Cradle Mass & Stability (`cad model inspect`):** **2.595 kg** (`< 15.0 kg` target), comprising `12×12×1.0 mm` CRCA mild steel A-frame (`0.952 kg` incl. brackets/gussets/feet), `4 mm` scalloped frosted PMMA acrylic basket assembly (`0.713 kg` total: `0.453 kg` acrylic panels + `0.120 kg` quilted linen/cotton mattress + `0.017 kg` wetness grid + hangers/lug/DHT22/strikers), `12V` worm-gear drive + `608ZZ` bearings + `M6` flat-lock + smoked guard (`0.339 kg`), and `0.590 kg` electronics stack (matte charcoal ABS box `0.310 kg`, `3 × 18650` cells + holder/BMS `0.195 kg`, round acoustic speaker + grille `0.085 kg`). Mattress COM Y at `+6.0°` stop = `14.48 mm` inside `±128.0 mm` stance.
- **Standalone 3D ESP32 Electronics Assembly (`electronics_circuit_3d`):** `112.0 × 84.0 × 36.0 mm`, `36` parts (`0.310 kg`) inside a cutaway matte charcoal ABS enclosure + clear PMMA cover containing green FR4 PCB, copper/ENIG buses, ESP32 DevKit V1, LM2596S buck, `1N5822` OR-ing diodes, `F1` 2.5A fuse, `K1` 5V relay, `IRLZ44N` MOSFET + heatsink, DFPlayer Mini, DS3231 + CR2032, MicroSD module, mushroom E-Stop, `SW2/SW3`, buzzer, and `D7` alarm LED.
- **Deliverables (`cad_1ft/`):** `cad_1ft/STEP/smart_cradle_1ft.step`, `cad_1ft/STEP/esp32_circuit_3d.step`, `cad_1ft/GLB/smart_cradle_1ft.glb`, `cad_1ft/GLB/esp32_circuit_3d.glb`, `cad_1ft/3MF/smart_cradle_1ft.3mf`, `cad_1ft/STL/smart_cradle_1ft.stl`, `cad_1ft/DXF/acrylic_cut_1ft.dxf`, `cad_1ft/PDF/smart_cradle_1ft_drawing.pdf` (`1:5` A3 third-angle drawing).

### 10.2 Deep Electrical Circuit Analysis, Firmware (`esp32_firmware/smart_cradle_esp32.ino`) & Hardware Checks
- **Schematic & Firmware:** `smart_cradle_circuit_diagram.svg` (`SC-C4-ELEC-01`) & `esp32_firmware/smart_cradle_esp32.ino` (`465` lines, `platformio.ini`).
1. **Schottky UPS OR-ing & Brownout Prevention (`D1, D2: 1N5822`, `C1: 1000 µF`, `D3: SMBJ15A`, `F1: 2.5A`):** Isolates the `12V 2A` SMPS from the `3S 18650` BMS pack so mains loss switches cleanly without back-feed or ESP32 brownout; `R1/R2 (100kΩ/33kΩ)` into `GPIO34` detects mains loss immediately (`2.97 V`). Charge 3S pack via its dedicated `12.6 V` CC/CV BMS port.
2. **Hardware-Series Fail-Safe Motor Cutoff (`SW1 NC E-Stop` + `K1 NO Relay`):** Placed in physical series with `+12V_MOT_SAFE`. `K1` is driven by `Q1 (2N2222)` with `R3a (10 kΩ)` pull-down on `GPIO25` and `D4 (1N4148)` flyback so any MCU reset, crash, or E-Stop press opens motor power in hardware.
3. **Ultrasonic `20 kHz` Quiet PWM Drive (`Q2: IRLZ44N`):** Driven at `20 kHz` LEDC PWM (`GPIO26` via `R4: 220 Ω` + `R5: 10 kΩ` pull-down, supporting Arduino-ESP32 `v2.x` & `v3.x` cores) above human hearing (`< 40 dB` noise), with `D5 (1N5822)` flyback + `C2 (100 nF)` snubber directly across `M1` terminals.
4. **Stationary Cradle Simplification (`HC-SR04` Removed):** Because the outer CRCA A-frame rests stationary on non-slip floor pads, `HC-SR04` (`GPIO32/33`, `R6/R7`) is removed cleanly (`GPIO32/33` left spare); internal basket travel is physically arrested at `±6°` by bumpers + `SW4` (`GPIO13`) NC limit switch.
5. **RC-Matched Microamp Wetness Grid (`GPIO27` + `R8: 100 kΩ` → `GPIO36 ADC1`):** Excited for **`45 ms` every `5 s`** (`>= 4.5τ` for `R8=100kΩ, C3=100nF`, `0.9%` duty, `≤ 33 µA`) with `BAT54S` ESD clamp (`D6`) so dry readings settle cleanly above `3.26 V` (`WET_THRESHOLD_MV = 1450 mV`) without electrolysis or `ADC2`/Wi-Fi conflicts.
6. **DFPlayer Hum Suppression & Safe Boot Pins:** `R9 (1 kΩ)` inline on `GPIO17 (TX2) → RX` + `C4 (470 µF)` local decoupling on `+5V_LOGIC` (`F2: 1.5A PPTC`). `GPIO12` left unused; `GPIO2` (buzzer NPN `Q3`) held LOW at boot (`R13: 10 kΩ`); `GPIO15` sinks Alarm LED (`330 Ω`) from `+3V3_IO`.
7. **Stationary 1×1×1 ft BOM Impact:** 11 subsystems (incl. `12V` worm-gear drive `₹380`, `4 mm` acrylic + cotton pad `₹480`, `12×12` CRCA frame `₹520`, and `₹180` discrete protection pack; `-₹50` HC-SR04 removed) total **₹3,730** (**₹770** contingency below the **₹4,500** budget ceiling).
