#include "orbit.h"

#include <Arduino.h>

const double GRAVITY = 6.67430e-11;
const double EARTH_MASS_KG = 5.97219e24;
const double EARTH_RADIUS_M = 6371000;
const double EARTH_ROTATION_RAD_S = 7.2921159e-5;
const double ALTITUDE_M = 400000;
const double INCLINATION_RAD = 0.5;
const double TIME_COMPRESSION = 90;  // one orbit takes about 62 s

const double RADIUS_M = EARTH_RADIUS_M + ALTITUDE_M;

static unsigned long interval = 1000;
static unsigned long lastPosition = 0;

void setOrbitInterval(long ms) {
  if (ms > 0) interval = ms;
}

static void printPosition(double x, double y, double z) {
  Serial.print("POS ");
  Serial.print(x);
  Serial.print(" ");
  Serial.print(y);
  Serial.print(" ");
  Serial.println(z);
}

void sendOrbitPosition() {
  if (millis() - lastPosition < interval) return;
  lastPosition = millis();

  static const double period = 2 * PI * sqrt(pow(RADIUS_M, 3) / (GRAVITY * EARTH_MASS_KG));
  double seconds = lastPosition / 1000.0 * TIME_COMPRESSION;
  double angle = 2 * PI * seconds / period;
  double x = RADIUS_M * cos(angle);
  double y = RADIUS_M * sin(angle) * cos(INCLINATION_RAD);
  double z = RADIUS_M * sin(angle) * sin(INCLINATION_RAD);

  // The Earth turns east under the orbit, so its axes see the satellite turn west.
  double turn = EARTH_ROTATION_RAD_S * seconds;
  printPosition(x * cos(turn) + y * sin(turn), y * cos(turn) - x * sin(turn), z);
}
