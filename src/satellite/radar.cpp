#include "radar.h"

#include <Arduino.h>
#include <Servo.h>

const int SERVO_PIN = 13;
const int TRIGGER_PIN = 8;
const int ECHO_PIN = 9;
const unsigned long STEP_INTERVAL_MS = 20;
const unsigned long MEASURE_INTERVAL_MS = 80;
const unsigned long ECHO_TIMEOUT_US = 25000;
const float US_PER_CM = 58.2;  // the sound goes and comes back

Radar radar = {90, 0, true};

static Servo servo;
static bool sweeping = true;
static int direction = 1;
static unsigned long lastStep = 0;
static unsigned long lastMeasure = 0;

void beginRadar() {
  servo.attach(SERVO_PIN);
  servo.write(radar.angle);
  pinMode(TRIGGER_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);
}

void sweepRadar() {
  if (!sweeping || millis() - lastStep < STEP_INTERVAL_MS) return;
  lastStep = millis();
  radar.angle = constrain(radar.angle + direction, 0, 180);
  if (radar.angle == 180) direction = -1;
  if (radar.angle == 0) direction = 1;
  servo.write(radar.angle);
}

void measureDistance() {
  if (!radar.distanceOn || millis() - lastMeasure < MEASURE_INTERVAL_MS) return;
  lastMeasure = millis();
  digitalWrite(TRIGGER_PIN, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIGGER_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIGGER_PIN, LOW);
  radar.distance = pulseIn(ECHO_PIN, HIGH, ECHO_TIMEOUT_US) / US_PER_CM;
}

void stopRadar() {
  sweeping = false;
  servo.detach();  // without signal the servo does not tremble
}

static void attachServo() {
  if (!servo.attached()) servo.attach(SERVO_PIN);
}

void resumeRadar() {
  attachServo();
  sweeping = true;
}

void pointRadar(int angle) {
  sweeping = false;
  radar.angle = constrain(angle, 0, 180);
  servo.write(radar.angle);
  attachServo();
}
