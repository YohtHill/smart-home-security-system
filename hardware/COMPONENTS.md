# Hardware Components Specification

## Core Components

### 1. Microcontroller
- **Model**: Arduino Uno (or compatible)
- **Processor**: ATmega328P
- **Clock Speed**: 16 MHz
- **Flash Memory**: 32 KB
- **SRAM**: 2 KB
- **EEPROM**: 1 KB
- **Digital I/O Pins**: 14 (6 PWM)
- **Analog Input Pins**: 6
- **Operating Voltage**: 5V

### 2. Infrared Sensor
- **Type**: IR Break Beam Sensor
- **Operating Voltage**: 3.3V - 5V
- **Output Signal**: Digital (HIGH/LOW)
- **Detection Range**: Adjustable (typically 0-30cm)
- **Response Time**: < 10ms
- **Purpose**: Motion/presence detection

### 3. DHT11 Temperature & Humidity Sensor
- **Temperature Range**: 0-50°C (±2°C accuracy)
- **Humidity Range**: 20-90% RH (±5% accuracy)
- **Sampling Rate**: 1Hz (once per second)
- **Operating Voltage**: 3-5.5V
- **Interface**: Single-wire serial
- **Purpose**: Environmental monitoring

### 4. Light Dependent Resistor (LDR)
- **Type**: Photoresistor
- **Resistance Range**: Dark: ~1MΩ, Light: ~10kΩ
- **Spectral Peak**: 540nm
- **Response Time**: ~20ms
- **Operating Voltage**: 5V
- **Purpose**: Ambient light detection

### 5. OLED Display
- **Model**: SSD1306
- **Resolution**: 128x64 pixels
- **Interface**: I2C (0x3C address)
- **Operating Voltage**: 3.3V
- **Color**: Monochrome (white)
- **Viewing Angle**: >160°
- **Purpose**: Status display

### 6. LEDs
- **Quantity**: 3
- **Colors**: Red (Security), Green (Light), Blue (AC)
- **Forward Voltage**: 2.0-3.2V (depending on color)
- **Forward Current**: 20mA
- **Purpose**: Visual status indicators

### 7. Buzzer
- **Type**: Active Buzzer
- **Operating Voltage**: 3-5V
- **Sound Output**: ~85dB at 10cm
- **Frequency**: 2.7kHz typical
- **Current Consumption**: <30mA
- **Purpose**: Audible alarm

## Power Requirements

### Total Power Consumption
| Component | Voltage | Current | Power |
|-----------|---------|---------|-------|
| Arduino Uno | 5V | 50mA | 0.25W |
| IR Sensor | 5V | 20mA | 0.10W |
| DHT11 | 5V | 2.5mA | 0.013W |
| OLED Display | 3.3V | 20mA | 0.066W |
| LEDs (3x) | 5V | 60mA | 0.30W |
| Buzzer | 5V | 30mA | 0.15W |
| **Total** | **5V** | **~182.5mA** | **~0.91W** |

### Power Supply Recommendations
- **Minimum**: 5V, 500mA USB power supply
- **Recommended**: 5V, 1A regulated power supply
- **Battery Option**: 9V battery with 5V regulator

## Circuit Design

### Schematic Overview
```
Power (5V) ─┬─ Arduino ─┬─ IR Sensor (Pin 5)
            │           ├─ DHT11 (Pin 2)
            │           ├─ LDR (A0 with 10kΩ pull-down)
            │           ├─ OLED (I2C: SDA, SCL)
            │           ├─ LED_Light (Pin 8 + 220Ω)
            │           ├─ LED_AC (Pin 9 + 220Ω)
            │           ├─ LED_Security (Pin 10 + 220Ω)
            │           └─ Buzzer (Pin 7)
            │
            └─ Common Ground
```

### Pin Configuration Details

#### Digital Pins
| Pin | Component | Resistor | Notes |
|-----|-----------|----------|-------|
| 2 | DHT11 Data | 10kΩ pull-up | Temperature/Humidity |
| 5 | IR Sensor | None | Digital input |
| 7 | Buzzer | None | Active LOW |
| 8 | LED (Light) | 220Ω | Current limiting |
| 9 | LED (AC) | 220Ω | Current limiting |
| 10 | LED (Security) | 220Ω | Current limiting |

#### Analog Pins
| Pin | Component | Circuit | Notes |
|-----|-----------|---------|-------|
| A0 | LDR | Voltage divider with 10kΩ | Light sensing |

#### I2C Pins
| Pin | Component | Connection |
|-----|-----------|------------|
| A4 (SDA) | OLED | Data line |
| A5 (SCL) | OLED | Clock line |

## Component Specifications

### IR Break Beam Sensor
```
Specifications:
- Transmitter: IR LED (940nm)
- Receiver: Phototransistor
- Detection Method: Beam interruption
- Output: Digital (HIGH when beam broken)
- Response Time: < 10ms
- Operating Distance: 0-30cm (adjustable)
- Ambient Light Immunity: Yes
```

### DHT11 Sensor
```
Electrical Characteristics:
- Power Supply: 3-5.5V DC
- Current: 2.5mA max
- Sampling Period: 1 second
- Signal Transmission: Single-bus
- Data Format: 40-bit (16-bit humidity, 16-bit temp, 8-bit checksum)

Accuracy:
- Humidity: ±5% RH
- Temperature: ±2°C
- Resolution: 1% RH, 1°C
```

### LDR Circuit
```
Voltage Divider Configuration:
  Vcc (5V)
    │
    │
  LDR (variable)
    │
    │─── To A0
    │
    │
  10kΩ (fixed)
    │
    │
  GND

Calculation:
  Vout = 5V × (10kΩ / (R_LDR + 10kΩ))
  R_LDR = 10kΩ × (5V / Vout - 1)
```

### LED Current Limiting
```
Resistor Calculation:
  R = (V_supply - V_LED) / I_LED
  
For typical values:
  V_supply = 5V
  V_LED = 2.0V (varies by color)
  I_LED = 20mA
  
  R = (5V - 2.0V) / 0.02A = 150Ω
  
Using 220Ω provides:
  I = (5V - 2.0V) / 220Ω ≈ 13.6mA (safer for LEDs)
```

## Assembly Instructions

### Step 1: Prepare Components
1. Gather all components listed above
2. Check each component for damage
3. Prepare breadboard or PCB

### Step 2: Power Connections
1. Connect 5V and GND rails on breadboard
2. Connect Arduino 5V to breadboard positive rail
3. Connect Arduino GND to breadboard negative rail

### Step 3: Sensor Connections
1. **IR Sensor**:
   - VCC → 5V
   - GND → GND
   - OUT → Digital Pin 5

2. **DHT11**:
   - VCC → 5V
   - GND → GND
   - DATA → Digital Pin 2
   - Add 10kΩ pull-up resistor between DATA and 5V

3. **LDR Circuit**:
   - Connect LDR between 5V and A0
   - Connect 10kΩ resistor between A0 and GND

### Step 4: Display Connection
1. **OLED (I2C)**:
   - VCC → 3.3V (or 5V if module supports)
   - GND → GND
   - SDA → A4 (or SDA pin)
   - SCL → A5 (or SCL pin)

### Step 5: Output Devices
1. **LEDs**:
   - Anode → Digital Pin (8, 9, 10)
   - Cathode → 220Ω resistor → GND

2. **Buzzer**:
   - Positive → Digital Pin 7
   - Negative → GND

### Step 6: Final Checks
1. Verify all connections against schematic
2. Check for short circuits
3. Ensure proper polarity for all components
4. Test with multimeter if available

## Testing Procedure

### 1. Power Test
- Connect power supply
- Verify Arduino power LED illuminates
- Check voltage at key points (5V, 3.3V)

### 2. Sensor Test
- **IR Sensor**: Wave hand, check output on pin 5
- **DHT11**: Check serial output for temperature/humidity
- **LDR**: Cover/uncover, monitor A0 readings

### 3. Display Test
- Verify OLED initialization message
- Check all display segments work

### 4. Output Test
- Test each LED individually
- Verify buzzer sounds when triggered

## Safety Considerations

### Electrical Safety
1. **Voltage Levels**: Keep within component specifications
2. **Current Limits**: Use appropriate resistors for LEDs
3. **Polarity**: Observe correct polarity for all components
4. **Heat Dissipation**: Ensure adequate ventilation

### Component Protection
1. **ESD Protection**: Handle sensitive components carefully
2. **Mechanical Protection**: Secure components properly
3. **Environmental Protection**: Keep away from moisture

### Operational Safety
1. **Supervision**: Monitor system during initial testing
2. **Emergency Stop**: Have power disconnect available
3. **Fire Safety**: Keep flammable materials away

## Troubleshooting Guide

### Common Issues

| Symptom | Possible Cause | Solution |
|---------|---------------|----------|
| No power | Loose connection | Check power connections |
| Sensor not working | Wrong pin assignment | Verify pin mappings |
| Display blank | I2C address mismatch | Check address (usually 0x3C) |
| LEDs too dim/bright | Incorrect resistor value | Adjust current limiting resistors |
| Buzzer continuous | Active HIGH/LOW confusion | Check buzzer type and code |

### Debugging Steps
1. **Systematic Testing**: Test each component individually
2. **Voltage Checks**: Verify voltages at key points
3. **Signal Tracing**: Follow signals through the circuit
4. **Code Verification**: Check pin assignments in code

## Maintenance

### Regular Checks
1. **Monthly**: Clean sensors and check connections
2. **Quarterly**: Verify calibration and accuracy
3. **Annually**: Complete system inspection

### Component Replacement
- Keep spare components for critical parts
- Document component specifications for replacement
- Test replacements before full integration

## References

### Datasheets
- Arduino Uno: https://store.arduino.cc/products/arduino-uno-rev3
- DHT11: https://www.mouser.com/datasheet/2/758/DHT11-Technical-Data-Sheet-Translated-Version-1143054.pdf
- SSD1306: https://cdn-shop.adafruit.com/datasheets/SSD1306.pdf
- IR Sensor: Manufacturer-specific datasheet

### Additional Resources
- Arduino Reference: https://www.arduino.cc/reference/en/
- Adafruit Learning: https://learn.adafruit.com/
- Circuit Design Tools: https://www.circuito.io/

---

**Note**: This hardware specification is designed for educational purposes. Always verify component specifications with manufacturer datasheets before implementation.