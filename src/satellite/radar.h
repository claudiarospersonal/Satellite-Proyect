// Ultrasonic sensor on a servo that sweeps 180 degrees.

#pragma once

struct Radar {
  int angle;       // degrees
  float distance;  // cm, or 0 without echo
  bool distanceOn;
};

extern Radar radar;

void beginRadar();
void sweepRadar();
void measureDistance();
void stopRadar();
void resumeRadar();
void pointRadar(int angle);
