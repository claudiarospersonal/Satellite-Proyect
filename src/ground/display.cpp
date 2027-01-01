#include "display.h"

#include <LiquidCrystal.h>

static LiquidCrystal lcd(13, 12, 6, 4, 3, 2);  // RS, E, D4, D5, D6, D7

void beginDisplay() {
  lcd.begin(16, 2);
  lcd.print("System ready");
}

void showConnected() {
  lcd.clear();
  lcd.setCursor(3, 0);
  lcd.print("Connected");
}

void showMean(float celsius) {
  lcd.clear();
  lcd.print("Mean temp:");
  lcd.setCursor(0, 1);
  lcd.print(celsius, 1);
  lcd.print(" C");
}
