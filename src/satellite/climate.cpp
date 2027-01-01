#include "climate.h"

#include <Arduino.h>
#include <DHT.h>

#include "lora.h"

const int DHT_PIN = 2;
const unsigned long READ_INTERVAL_MS = 3000;
const int MAX_READINGS = 50;
const int FAILURES_TO_REPORT = 3;

Climate climate = {0, 0, true, true, false, false};

static DHT dht(DHT_PIN, DHT11);
static float readings[MAX_READINGS];
static int readingCount = 0;
static int failures = 0;
static unsigned long lastRead = 0;

static void saveReading(float temperature) {
  if (readingCount == MAX_READINGS) {
    memmove(readings, readings + 1, sizeof(readings) - sizeof(readings[0]));
    readingCount--;
  }
  readings[readingCount++] = temperature;
}

static void readTemperature() {
  float temperature = dht.readTemperature();
  climate.temperatureFailed = isnan(temperature);
  if (!climate.temperatureFailed) {
    climate.temperature = temperature;
    saveReading(temperature);
  }
}

static void readHumidity() {
  float humidity = dht.readHumidity();
  climate.humidityFailed = isnan(humidity);
  if (!climate.humidityFailed) climate.humidity = humidity;
}

static void reportFailures() {
  failures = climate.temperatureFailed && climate.humidityFailed ? failures + 1 : 0;
  if (failures == FAILURES_TO_REPORT) {
    lora.println("1!2");
    failures = 0;
  }
}

void beginClimate() {
  dht.begin();
  delay(2000);  // the DHT11 needs this time before the first reading
  readTemperature();
}

void readClimate() {
  if (millis() - lastRead < READ_INTERVAL_MS) return;
  lastRead = millis();
  if (climate.temperatureOn) readTemperature();
  if (climate.humidityOn) readHumidity();
  reportFailures();
}

float meanTemperature() {
  if (readingCount == 0) return climate.temperature;
  float sum = 0;
  for (int i = 0; i < readingCount; i++) sum += readings[i];
  return sum / readingCount;
}
