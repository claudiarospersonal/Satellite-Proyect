#include "lora.h"

const int RX_PIN = 10;
const int TX_PIN = 11;

SoftwareSerial lora(RX_PIN, TX_PIN);

void beginLora() {
  lora.begin(9600);
}
