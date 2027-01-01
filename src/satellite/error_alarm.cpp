#include "error_alarm.h"

#include <Arduino.h>

#include "climate.h"

const int LED_PIN = 6;
const int BUZZER_PIN = 7;
const int TONE_HZ = 1000;
const unsigned long FLASH_MS = 300;

static unsigned long lastFlash = 0;

void beginErrorAlarm() {
  pinMode(LED_PIN, OUTPUT);
  pinMode(BUZZER_PIN, OUTPUT);
}

static void flashLed() {
  if (millis() - lastFlash < FLASH_MS) return;
  lastFlash = millis();
  digitalWrite(LED_PIN, !digitalRead(LED_PIN));
}

void updateErrorAlarm() {
  if (climate.temperatureFailed || climate.humidityFailed) flashLed();
  else digitalWrite(LED_PIN, LOW);

  if (climate.temperatureFailed && climate.humidityFailed) tone(BUZZER_PIN, TONE_HZ);
  else noTone(BUZZER_PIN);
}
