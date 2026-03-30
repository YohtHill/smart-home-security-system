#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <DHT.h>
#include <Wire.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);

// ========== Pin Definitions ==========
#define IR_BREAK_PIN 5
#define LDR_PIN A0
#define LED_LIGHT 8
#define LED_AC 9
#define LED_SECURITY 10
#define BUZZER_PIN 7

#define DHTPIN 2
#define DHTTYPE DHT11

DHT dht(DHTPIN, DHTTYPE);

// ========== Parameters ==========
const int LDR_THRESHOLD = 500;
const unsigned long LIGHT_ON_TIME = 5000;
const unsigned long SECURITY_TIMEOUT = 10000;
const unsigned long BEEP_COOLDOWN = 15000;

unsigned long lastTriggerTime = 0;
unsigned long lastMotionTime = 0;
unsigned long lastBeepTime = 0;

unsigned long lastPrintTime = 0;
const unsigned long PRINT_INTERVAL = 3000;

bool lastIRState = LOW;
bool lightOn = false;


// ========== Initialization ==========
void setup() {
  Serial.begin(9600);

  pinMode(IR_BREAK_PIN, INPUT);
  pinMode(LED_LIGHT, OUTPUT);
  pinMode(LED_AC, OUTPUT);
  pinMode(LED_SECURITY, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);

  digitalWrite(BUZZER_PIN, HIGH);  // Active low, initialize to off

  dht.begin();

  // OLED Initialization
  if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    Serial.println("OLED initialization failed!");
    while (true);
  }
  display.clearDisplay();
  display.display();

  lastIRState = digitalRead(IR_BREAK_PIN);
}


// ========== Main Loop ==========
void loop() {

  // Read sensors
  int irVal = digitalRead(IR_BREAK_PIN);
  bool beamBlocked = (irVal == HIGH);   // HIGH = blocked (someone present)

  int ldrVal = analogRead(LDR_PIN);
  bool isDark = (ldrVal > LDR_THRESHOLD);

  float temp = dht.readTemperature();
  float humi = dht.readHumidity();

  // AC light (temperature > 30°C)
  bool acOn = (temp > 30);
  digitalWrite(LED_AC, acOn ? HIGH : LOW);

  // Motion detected → update timer
  if (beamBlocked) {
    lastMotionTime = millis();
  }

  // Buzzer: rising edge trigger
  bool risingEdge = (!lastIRState && beamBlocked);
  bool canBeep = (millis() - lastBeepTime > BEEP_COOLDOWN);

  if (risingEdge && canBeep) {
    digitalWrite(BUZZER_PIN, LOW);
    delay(150);
    digitalWrite(BUZZER_PIN, HIGH);
    lastBeepTime = millis();
  }

  lastIRState = beamBlocked;

  // Light logic (night + motion)
  if (!isDark) {
    lightOn = false;
    digitalWrite(LED_LIGHT, LOW);
  } else {
    if (beamBlocked) {
      lastTriggerTime = millis();
      lightOn = true;
      digitalWrite(LED_LIGHT, HIGH);
    }

    if (millis() - lastTriggerTime > LIGHT_ON_TIME) {
      lightOn = false;
      digitalWrite(LED_LIGHT, LOW);
    }
  }

  // Security light logic (dark + no motion >= 30 seconds)
  bool securityOn = false;

  if (isDark) {
    if (!beamBlocked && (millis() - lastMotionTime > SECURITY_TIMEOUT)) {
      digitalWrite(LED_SECURITY, HIGH);
      securityOn = true;
    } else {
      digitalWrite(LED_SECURITY, LOW);
    }
  } else {
    digitalWrite(LED_SECURITY, LOW);
  }

  // OLED Display
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);

  display.setCursor(0, 0);
  display.print("Light: ");
  display.println(lightOn ? "ON" : "OFF");

  display.setCursor(0, 12);
  display.print("Temp:");
  display.print(temp);
  display.print("C  H:");
  display.print(humi);
  display.println("%");

  display.setCursor(0, 24);
  display.print("AC:");
  display.print(acOn ? "ON" : "OFF");
  display.print("  Sec:");
  display.println(securityOn ? "ON" : "OFF");

  display.setCursor(0, 36);
  display.print("Beam:");
  display.println(beamBlocked ? "YES" : "NO");

  display.setCursor(0, 48);
  display.print("LDR:");
  display.print(ldrVal);
  display.print(" Dark:");
  display.println(isDark ? "YES" : "NO");

  display.display();

  // Serial Monitor Output (every 3 seconds)
  if (millis() - lastPrintTime > PRINT_INTERVAL) {
    Serial.println("------ STATUS ------");
    Serial.print("IR Value: "); Serial.println(irVal);
    Serial.print("BeamBlocked: "); Serial.println(beamBlocked ? "YES" : "NO");
    Serial.print("LDR: "); Serial.println(ldrVal);
    Serial.print("Dark: "); Serial.println(isDark ? "YES" : "NO");
    Serial.print("Light: "); Serial.println(lightOn ? "ON" : "OFF");
    Serial.print("Temp: "); Serial.println(temp);
    Serial.print("Humi: "); Serial.println(humi);
    Serial.print("Security LED: "); Serial.println(securityOn ? "ON" : "OFF");
    Serial.println("---------------------\n");

    lastPrintTime = millis();
  }

  delay(10);
}