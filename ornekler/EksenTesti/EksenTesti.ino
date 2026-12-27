// Yalnızca benzetim. D2 adım, D3 yön, D4 işlem sonu. Gerçek makineye bağlamayın.
const byte STEP_PIN = 2, DIR_PIN = 3, FINISH_PIN = 4;
void stroke(bool forward) {
  digitalWrite(DIR_PIN, forward ? HIGH : LOW);
  delayMicroseconds(30);
  for (int i = 0; i < 2500; i++) {
    digitalWrite(STEP_PIN, HIGH);
    delayMicroseconds(250);
    digitalWrite(STEP_PIN, LOW);
    delayMicroseconds(250);
  }
}
void setup() {
  pinMode(STEP_PIN, OUTPUT);
  pinMode(DIR_PIN, OUTPUT);
  pinMode(FINISH_PIN, OUTPUT);
  stroke(true);
  delayMicroseconds(1000);
  stroke(false);
  digitalWrite(FINISH_PIN, HIGH);
}
void loop() {}
