#include <Arduino.h>

void setup() {
  Serial.begin(115200);
  while (!Serial) {
    ; 
  }
  Serial.println("Serial Port Initialized");
}

void loop() {
  if (Serial.available()) {
    String data = "encoder_data";
    Serial.println(data);
  }
}