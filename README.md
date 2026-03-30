# Smart Home Security System with Environmental Monitoring

## Project Overview
This project implements an intelligent home security and environmental monitoring system using Arduino. The system integrates multiple sensors to provide comprehensive home automation and security features, including motion detection, ambient light sensing, temperature/humidity monitoring, and visual status display.

## Features

### 1. **Motion Detection & Security**
- Infrared sensor for human presence detection
- Automatic security lighting when motion is detected in darkness
- Buzzer alarm with cooldown period to prevent continuous beeping
- Visual indicators for security status

### 2. **Environmental Monitoring**
- DHT11 sensor for temperature and humidity measurement
- Automatic AC indicator (turns on when temperature exceeds 30°C)
- Light-dependent resistor (LDR) for ambient light detection

### 3. **User Interface**
- 128x64 OLED display for real-time status monitoring
- Serial monitor output for debugging and data logging
- Multiple LED indicators for different system states

### 4. **Automation Logic**
- Automatic lighting based on motion and ambient light
- Security lighting when no motion is detected for extended periods in darkness
- Temperature-based AC control indication
- Intelligent buzzer control with anti-annoyance features

## Hardware Components

| Component | Quantity | Purpose |
|-----------|----------|---------|
| Arduino Board | 1 | Main microcontroller |
| Infrared Sensor | 1 | Motion detection |
| DHT11 Sensor | 1 | Temperature & humidity |
| LDR (Light Dependent Resistor) | 1 | Ambient light detection |
| OLED Display (128x64) | 1 | Status display |
| LEDs | 3 | Visual indicators (Light, AC, Security) |
| Buzzer | 1 | Audible alarm |
| Resistors | As needed | Circuit protection |

## Pin Configuration

| Pin | Component | Function |
|-----|-----------|----------|
| 2 | DHT11 Data | Temperature/Humidity |
| 5 | IR Sensor | Motion detection input |
| 7 | Buzzer | Alarm output |
| 8 | LED (Light) | Light status indicator |
| 9 | LED (AC) | AC status indicator |
| 10 | LED (Security) | Security status indicator |
| A0 | LDR | Ambient light sensing |
| SDA, SCL | OLED Display | I2C communication |

## System Logic

### Light Control
- **Condition**: Dark environment + Motion detected
- **Action**: Light turns ON for 5 seconds
- **Indicator**: LED_LIGHT illuminates

### Security Mode
- **Condition**: Dark environment + No motion for 10 seconds
- **Action**: Security light turns ON
- **Indicator**: LED_SECURITY illuminates

### AC Control
- **Condition**: Temperature > 30°C
- **Action**: AC indicator turns ON
- **Indicator**: LED_AC illuminates

### Alarm System
- **Condition**: Motion detected + 15 seconds since last beep
- **Action**: Buzzer sounds for 150ms
- **Purpose**: Alert without being annoying

## Installation & Setup

### 1. Hardware Setup
1. Connect all components according to the pin configuration table
2. Ensure proper power supply to Arduino
3. Verify all connections are secure

### 2. Software Requirements
- Arduino IDE (version 1.8.0 or later)
- Required libraries:
  - Adafruit_GFX
  - Adafruit_SSD1306
  - DHT sensor library
  - Wire library (built-in)

### 3. Library Installation
1. Open Arduino IDE
2. Go to **Sketch → Include Library → Manage Libraries**
3. Search and install:
   - "Adafruit GFX Library"
   - "Adafruit SSD1306"
   - "DHT sensor library"

### 4. Uploading Code
1. Connect Arduino to computer via USB
2. Select correct board and port in Arduino IDE
3. Open `smart_home_security_system.ino`
4. Click **Upload**

## Configuration Parameters

| Parameter | Default Value | Description |
|-----------|---------------|-------------|
| `LDR_THRESHOLD` | 500 | Light/dark threshold |
| `LIGHT_ON_TIME` | 5000 ms | Duration light stays ON |
| `SECURITY_TIMEOUT` | 10000 ms | Time before security light activates |
| `BEEP_COOLDOWN` | 15000 ms | Minimum time between beeps |
| `PRINT_INTERVAL` | 3000 ms | Serial output frequency |

## Display Information

The OLED display shows:
1. **Line 1**: Light status (ON/OFF)
2. **Line 2**: Temperature and Humidity
3. **Line 3**: AC status and Security light status
4. **Line 4**: Beam status (blocked/clear)
5. **Line 5**: LDR value and Dark status

## Serial Monitor Output

The system outputs status information every 3 seconds:
- IR sensor value and beam status
- LDR reading and dark status
- Light status
- Temperature and humidity readings
- Security LED status

## Testing & Calibration

### 1. Sensor Testing
- **IR Sensor**: Wave hand in front to test motion detection
- **LDR**: Cover sensor to test dark detection
- **DHT11**: Verify temperature/humidity readings are reasonable
- **OLED**: Check all display elements are visible

### 2. Calibration
- Adjust `LDR_THRESHOLD` based on ambient lighting conditions
- Modify `SECURITY_TIMEOUT` for different sensitivity requirements
- Adjust `BEEP_COOLDOWN` for desired alarm frequency

## Troubleshooting

### Common Issues

| Issue | Possible Cause | Solution |
|-------|---------------|----------|
| No display | OLED not connected properly | Check I2C connections |
| Incorrect readings | Sensor wiring issues | Verify pin connections |
| Buzzer not working | Active-low configuration | Ensure pin is set HIGH initially |
| LEDs not lighting | Incorrect resistor values | Check current limiting resistors |

### Debugging Tips
1. Open Serial Monitor (9600 baud) to view system status
2. Verify each sensor individually before full integration
3. Check power supply stability
4. Ensure all libraries are correctly installed

## Project Applications

### Home Automation
- Automatic lighting control
- Energy-efficient operation
- Security enhancement

### Educational Use
- Learning sensor integration
- Understanding automation logic
- Embedded systems programming

### Prototyping
- Smart home system foundation
- IoT device development
- Environmental monitoring systems

## Future Enhancements

### Planned Features
1. **Wireless Connectivity**: Add WiFi/Bluetooth for remote monitoring
2. **Data Logging**: SD card support for historical data
3. **Mobile App**: Remote control via smartphone
4. **Power Management**: Battery backup and solar charging
5. **Additional Sensors**: Gas detection, water leakage, etc.

### Advanced Features
1. **Machine Learning**: Predictive behavior analysis
2. **Voice Control**: Integration with voice assistants
3. **Cloud Integration**: Real-time monitoring dashboard
4. **Camera Integration**: Visual security monitoring

## Safety Considerations

1. **Electrical Safety**: Ensure proper insulation and grounding
2. **Heat Management**: Monitor component temperatures
3. **Water Protection**: Keep electronics away from moisture
4. **Battery Safety**: Use appropriate battery types and charging circuits

## License

This project is developed for educational and personal use. Feel free to modify and distribute with proper attribution.

## Acknowledgments

- Arduino community for extensive libraries and support
- Sensor manufacturers for reliable components
- Open-source contributors for continuous improvement

## Contact & Support

For questions, suggestions, or contributions:
- Check the GitHub repository issues section
- Refer to the documentation in the `docs` folder
- Review the hardware schematics in the `hardware` folder

---

**Note**: This project is part of an enterprise/embedded systems course. It demonstrates practical application of sensor integration, automation logic, and user interface design in embedded systems.