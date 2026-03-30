# Installation and Setup Guide

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Hardware Setup](#hardware-setup)
3. [Software Installation](#software-installation)
4. [Library Installation](#library-installation)
5. [Code Upload](#code-upload)
6. [Configuration](#configuration)
7. [Testing](#testing)
8. [Troubleshooting](#troubleshooting)

## Prerequisites

### Hardware Requirements
- Arduino Uno or compatible board
- USB cable (Type A to Type B)
- Computer with USB port
- All components listed in COMPONENTS.md
- Breadboard and jumper wires
- Multimeter (recommended for debugging)

### Software Requirements
- **Operating System**: Windows 10/11, macOS 10.14+, or Linux
- **Arduino IDE**: Version 1.8.0 or later
- **Internet Connection**: For library downloads

## Hardware Setup

### Step 1: Prepare Workspace
1. Clear a well-lit workspace
2. Gather all components
3. Organize components by type
4. Prepare breadboard and jumper wires

### Step 2: Basic Connections
```
1. Insert Arduino into breadboard (if using shield)
2. Connect power rails:
   - Red wire: 5V to positive rail
   - Black wire: GND to negative rail
3. Verify power with multimeter:
   - Positive rail: 5V ± 0.25V
   - Negative rail: 0V
```

### Step 3: Sensor Connections

#### Infrared Sensor
```
Connection:
  IR Sensor VCC → Breadboard 5V
  IR Sensor GND → Breadboard GND
  IR Sensor OUT → Arduino Digital Pin 5

Verification:
  - LED on IR sensor should illuminate
  - Output should be LOW when unobstructed
  - Output should be HIGH when beam broken
```

#### DHT11 Temperature/Humidity Sensor
```
Connection:
  DHT11 VCC → Breadboard 5V
  DHT11 GND → Breadboard GND
  DHT11 DATA → Arduino Digital Pin 2
  Add 10kΩ resistor between DATA and 5V

Verification:
  - Sensor should not feel hot
  - Check continuity with multimeter
```

#### LDR (Light Dependent Resistor)
```
Circuit:
  5V → LDR → A0 → 10kΩ resistor → GND

Connection:
  - Connect one LDR leg to 5V
  - Connect other LDR leg to A0
  - Connect 10kΩ resistor between A0 and GND

Verification:
  - Measure resistance: ~10kΩ in light, ~1MΩ in dark
```

### Step 4: Display Connection

#### OLED Display (SSD1306)
```
I2C Connection:
  OLED VCC → 3.3V (or 5V if module supports)
  OLED GND → GND
  OLED SDA → Arduino A4 (or SDA pin)
  OLED SCL → Arduino A5 (or SCL pin)

Verification:
  - Display should show initialization pattern
  - I2C address should be 0x3C (check with I2C scanner)
```

### Step 5: Output Devices

#### LEDs
```
For each LED (Light, AC, Security):
  Connection:
    LED Anode → Digital Pin (8, 9, or 10)
    LED Cathode → 220Ω resistor → GND

  Color Coding:
    - Pin 8: Green (Light status)
    - Pin 9: Blue (AC status)
    - Pin 10: Red (Security status)

Verification:
  - LEDs should illuminate when corresponding pin set HIGH
  - Check brightness is appropriate
```

#### Buzzer
```
Connection:
  Buzzer Positive → Digital Pin 7
  Buzzer Negative → GND

Note:
  - This is an ACTIVE buzzer (has internal oscillator)
  - Active LOW control in code
  - Initial state: HIGH (silent)

Verification:
  - Should beep when pin set LOW
  - Should be silent when pin set HIGH
```

### Step 6: Final Assembly Check
1. **Visual Inspection**:
   - Check all connections are secure
   - Verify no loose wires
   - Ensure no short circuits

2. **Continuity Test**:
   - Test power rails continuity
   - Verify ground connections
   - Check signal paths

3. **Power Test**:
   - Connect USB cable
   - Arduino power LED should illuminate
   - Check voltage at key points

## Software Installation

### Step 1: Install Arduino IDE
1. Download Arduino IDE from https://www.arduino.cc/en/software
2. Run installer and follow prompts
3. Launch Arduino IDE after installation

### Step 2: Configure Arduino IDE
1. **Select Board**:
   ```
   Tools → Board → Arduino AVR Boards → Arduino Uno
   ```

2. **Select Port**:
   ```
   Tools → Port → COMx (Arduino Uno)
   ```
   - On Windows: COM3, COM4, etc.
   - On macOS: /dev/cu.usbmodemXXXX
   - On Linux: /dev/ttyACM0 or /dev/ttyUSB0

3. **Configure Preferences** (Optional):
   ```
   File → Preferences
   ```
   - Enable "Show verbose output during compilation"
   - Enable "Show verbose output during upload"

## Library Installation

### Required Libraries
1. **Adafruit GFX Library** (Graphics library)
2. **Adafruit SSD1306** (OLED display driver)
3. **DHT sensor library** (Temperature/Humidity)
4. **Wire** (Built-in, for I2C communication)

### Installation Method 1: Library Manager
1. Open Arduino IDE
2. Go to **Sketch → Include Library → Manage Libraries**
3. Search for each library:
   - "Adafruit GFX Library" by Adafruit
   - "Adafruit SSD1306" by Adafruit
   - "DHT sensor library" by Adafruit
4. Click "Install" for each library

### Installation Method 2: Manual Installation
1. Download libraries from:
   - GFX: https://github.com/adafruit/Adafruit-GFX-Library
   - SSD1306: https://github.com/adafruit/Adafruit_SSD1306
   - DHT: https://github.com/adafruit/DHT-sensor-library

2. Extract ZIP files
3. Copy folders to Arduino libraries directory:
   - Windows: `Documents\Arduino\libraries\`
   - macOS: `~/Documents/Arduino/libraries/`
   - Linux: `~/Arduino/libraries/`

4. Restart Arduino IDE

### Verify Library Installation
1. Create new sketch
2. Try to include each library:
   ```cpp
   #include <Adafruit_GFX.h>
   #include <Adafruit_SSD1306.h>
   #include <DHT.h>
   ```
3. If no errors, libraries are installed correctly

## Code Upload

### Step 1: Open Project
1. Copy `smart_home_security_system.ino` to your Arduino projects folder
2. Open file in Arduino IDE
3. Verify code compiles without errors

### Step 2: Compile Code
1. Click **Verify** (checkmark icon)
2. Watch output in console
3. Should see:
   ```
   Sketch uses XXXXX bytes (XX%) of program storage space
   Global variables use XXXX bytes (XX%) of dynamic memory
   ```

### Step 3: Upload to Arduino
1. Ensure Arduino is connected via USB
2. Click **Upload** (right arrow icon)
3. Watch upload progress
4. Should see:
   ```
   Uploading...
   Done uploading.
   ```

### Step 4: Verify Upload
1. Check Arduino RX/TX LEDs blink during upload
2. After upload, Arduino should reset automatically
3. System should start running

## Configuration

### System Parameters
Edit these constants in the code for customization:

```cpp
// Light/Dark threshold (0-1023)
const int LDR_THRESHOLD = 500;

// Light duration after motion (milliseconds)
const unsigned long LIGHT_ON_TIME = 5000;

// Security light activation delay (milliseconds)
const unsigned long SECURITY_TIMEOUT = 10000;

// Minimum time between beeps (milliseconds)
const unsigned long BEEP_COOLDOWN = 15000;

// Serial output interval (milliseconds)
const unsigned long PRINT_INTERVAL = 3000;
```

### Calibration Procedure

#### 1. LDR Calibration
```cpp
void calibrateLDR() {
  Serial.println("LDR Calibration:");
  Serial.println("1. Expose to normal room light");
  Serial.print("   Reading: "); Serial.println(analogRead(LDR_PIN));
  Serial.println("2. Cover completely (dark)");
  delay(2000);
  Serial.print("   Reading: "); Serial.println(analogRead(LDR_PIN));
  Serial.println("3. Adjust LDR_THRESHOLD between these values");
}
```

#### 2. IR Sensor Calibration
- Adjust sensor distance for reliable detection
- Test with different objects (hand, paper, etc.)
- Verify consistent HIGH/LOW transitions

#### 3. Temperature Calibration
- Compare with known thermometer
- Allow sensor to stabilize (2-3 minutes)
- Check for consistent readings

## Testing

### Initial Power-On Test
1. **Visual Indicators**:
   - Arduino power LED: ON
   - IR sensor LED: ON
   - OLED display: Shows initialization

2. **Serial Monitor**:
   - Open Serial Monitor (Tools → Serial Monitor)
   - Set baud rate to 9600
   - Should see status messages every 3 seconds

### Functional Tests

#### Test 1: Motion Detection
```
Procedure:
  1. Wave hand in front of IR sensor
  2. Observe:
     - Serial output: "BeamBlocked: YES"
     - OLED display: "Beam: YES"
     - Green LED (Pin 8) should illuminate (if dark)
     - Buzzer should beep (if 15+ seconds since last beep)
```

#### Test 2: Light Sensing
```
Procedure:
  1. Cover LDR with hand
  2. Observe:
     - Serial output: "Dark: YES"
     - OLED display: "Dark: YES"
  3. Uncover LDR
  4. Observe change to "Dark: NO"
```

#### Test 3: Temperature/Humidity
```
Procedure:
  1. Monitor serial output
  2. Verify readings are reasonable:
     - Temperature: 15-35°C typical
     - Humidity: 30-80% typical
  3. If temperature > 30°C:
     - Blue LED (Pin 9) should illuminate
```

#### Test 4: Security Mode
```
Procedure:
  1. Ensure dark environment (cover LDR)
  2. Ensure no motion for 10+ seconds
  3. Observe:
     - Red LED (Pin 10) should illuminate
     - OLED display: "Sec: ON"
```

### Comprehensive Test Sequence
1. **Startup**: Verify all systems initialize
2. **Sensor Test**: Test each sensor individually
3. **Integration Test**: Test sensor interactions
4. **Stress Test**: Rapid sensor changes
5. **Duration Test**: Run for extended period

## Troubleshooting

### Common Issues and Solutions

#### Issue 1: Arduino Not Detected
```
Symptoms:
  - Port not listed in Tools → Port
  - "Board not found" error

Solutions:
  1. Check USB cable (some are power-only)
  2. Try different USB port
  3. Install Arduino drivers
  4. Restart computer
  5. Check Device Manager for COM port
```

#### Issue 2: Compilation Errors
```
Common Errors:
  - Library not found: Reinstall libraries
  - Undefined reference: Check library versions
  - Syntax errors: Verify code copy

Solution:
  1. Check error message details
  2. Verify all #include statements
  3. Check library compatibility
```

#### Issue 3: Upload Failed
```
Error Messages:
  - "avrdude: stk500_getsync()"
  - "Programmer not responding"

Solutions:
  1. Check board selection
  2. Check port selection
  3. Press reset button during upload
  4. Disconnect other USB devices
```

#### Issue 4: Sensors Not Working
```
Diagnosis:
  1. Check power to sensor
  2. Check signal connections
  3. Verify pin assignments
  4. Test with simple example code

Specific Sensors:
  - DHT11: Needs pull-up resistor
  - IR Sensor: Adjust sensitivity
  - LDR: Check voltage divider
```

#### Issue 5: Display Issues
```
Problems:
  - Blank display: Check I2C address
  - Garbled display: Check connections
  - No display: Check power (3.3V vs 5V)

Solution:
  1. Run I2C scanner to find address
  2. Check SDA/SCL connections
  3. Verify display initialization in code
```

### Debugging Tools

#### Serial Monitor
```cpp
// Add debug statements
Serial.print("Debug: Variable = ");
Serial.println(variable);

// Monitor specific points
if (debugMode) {
  Serial.println("Entering function X");
}
```

#### LED Indicators
- Add temporary LEDs for debugging
- Use to trace program flow
- Remove after debugging

#### Multimeter
- Measure voltages at key points
- Check continuity
- Measure current draw

### Advanced Troubleshooting

#### Logic Analyzer
For complex timing issues:
1. Monitor signal timing
2. Check for glitches
3. Verify communication protocols

#### Oscilloscope
For analog issues:
1. Check signal quality
2. Measure noise levels
3. Verify sensor outputs

## Maintenance

### Regular Checks
- **Weekly**: Clean sensors, check connections
- **Monthly**: Verify calibration, update software
- **Quarterly**: Complete system test

### Software Updates
1. Check for library updates
2. Backup current working version
3. Test updates in development environment
4. Deploy to production system

### Hardware Maintenance
1. **Cleaning**: Use compressed air for dust
2. **Inspection**: Check for corrosion or damage
3. **Replacement**: Keep spare components
4. **Documentation**: Update any changes

## Support Resources

### Online Resources
- Arduino Forum: https://forum.arduino.cc/
- Adafruit Learning System: https://learn.adafruit.com/
- Stack Overflow: https://stackoverflow.com/

### Documentation
- Project README.md
- Hardware specifications (COMPONENTS.md)
- Code comments and documentation

### Contact
For project-specific issues:
- Check GitHub repository issues
- Review documentation first
- Provide detailed error information

---

**Note**: This guide assumes basic familiarity with electronics and Arduino. If you encounter issues not covered here, please consult additional resources or seek assistance from experienced users.