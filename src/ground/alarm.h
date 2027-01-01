// Buzzer of the ground station.

#pragma once

void beginAlarm();
void soundAlarm(int toneHz, unsigned long durationMs);
void updateAlarm();
void setTemperatureLimit(float celsius);
void checkTemperature(float mean);
