// Klasik ESP32. Seri monitör hızını 115200 baud seçin.
void setup() {
  Serial.begin(115200);
}

void loop() {
  Serial.println("ESP32_OK");
  delay(1000);
}
