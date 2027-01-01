// Temperature and humidity from the DHT11.

#pragma once

struct Climate {
  float temperature;
  float humidity;
  bool temperatureOn;
  bool humidityOn;
  bool temperatureFailed;
  bool humidityFailed;
};

extern Climate climate;

void beginClimate();
void readClimate();
float meanTemperature();
