#include "alarm.h"

#include <Arduino.h>

const int BUZZER_PIN = 7;
const int HIGH_READINGS_TO_ALARM = 3;

static float temperatureLimit = 30;
static int highReadings = 0;
static bool sounding = false;
static unsigned long start = 0;
static unsigned long duration = 0;

void beginAlarm() {
  pinMode(BUZZER_PIN, OUTPUT);
}

void soundAlarm(int toneHz, unsigned long durationMs) {
  tone(BUZZER_PIN, toneHz);
  sounding = true;
  start = millis();
  duration = durationMs;
}

void updateAlarm() {
  if (!sounding || millis() - start < duration) return;
  noTone(BUZZER_PIN);
  sounding = false;
}

void setTemperatureLimit(float celsius) {
  temperatureLimit = celsius;
  Serial.print("New temperature limit: ");
  Serial.println(celsius);
}

void checkTemperature(float mean) {
  highReadings = mean > temperatureLimit ? highReadings + 1 : 0;
  if (highReadings < HIGH_READINGS_TO_ALARM) return;
  highReadings = 0;
  soundAlarm(2000, 1000);
  Serial.println("ALERT: mean temperature over the limit");
}
