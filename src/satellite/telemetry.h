// Message that the satellite sends every 3 s: "#:12 1:23.5 2:45.0 3:31.2 5:23.41 4:91"
// #: message number, 1: temperature, 2: humidity, 3: distance, 4: servo angle, 5: mean temperature

#pragma once

void beginTelemetry();
void sendTelemetry();
