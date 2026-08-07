int relayPin = 8;

void setup()
{
  pinMode(relayPin, OUTPUT);
  digitalWrite(relayPin, HIGH);   // lock closed initially
  Serial.begin(9600);
}

void loop()
{
  if (Serial.available() > 0)
  {
    char command = Serial.read();

    if (command == '1')   // FACE MATCHED
    {
      digitalWrite(relayPin, LOW);  // unlock
      delay(5000);                  // keep open 5 sec
      digitalWrite(relayPin, HIGH); // lock again
    }

    if (command == '0')   // FACE NOT MATCHED
    {
      digitalWrite(relayPin, HIGH); // keep locked
    }
  }
}