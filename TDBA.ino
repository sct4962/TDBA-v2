// Set variables
String bitsReceive;
String serialMessage;
int bitDelay;
int pinIn1Value;
int pinIn2Value;
int pinClockValue;

// Set pins of Arduino
int pinOut1 = 9;
int pinOut2 = 8;
int pinIn1 = 7;
int pinIn2 = 6;
int pinClockIn = 11;
int pinClockOut = 10;

// Connect the Arduino to Python prompt
void connection() {
  String response;
  
  while (true) {
    if (Serial.available() > 0) {
      response = Serial.readStringUntil('\n');
      response.trim();
      if (response.length() > 0) {
        bitDelay = response.toInt();
        Serial.println("connected");
        break;
      }      
    }
  }
}

// Setup
void setup() {
  Serial.begin(9600);
  pinMode(pinOut1, OUTPUT);
  pinMode(pinOut2, OUTPUT);
  pinMode(pinIn1, INPUT);
  pinMode(pinIn2, INPUT);
  pinMode(pinClockIn, INPUT);
  pinMode(pinClockOut, OUTPUT);
  connection();
}

// Send bit message
void sendMessage(String bits) {
  int bitClockValue = 1;

  for (int i = 0; i < bits.length(); i = i +1) {
    char bit = bits.charAt(i);
    if (bit == '1') {
      digitalWrite(pinOut1, LOW);
      digitalWrite(pinOut2, HIGH);
    } else if (bit == '0') {
      digitalWrite(pinOut1, HIGH);
      digitalWrite(pinOut2, LOW);
    }

    if (bitClockValue == 1) {
      digitalWrite(pinClockOut, HIGH);
      bitClockValue = 0;
    } else {
      digitalWrite(pinClockOut, LOW);
      bitClockValue = 1;
    }
    delayMicroseconds(bitDelay);
  }

  digitalWrite(pinOut1, LOW);
  digitalWrite(pinOut2, LOW);
  digitalWrite(pinClockOut, LOW);
}

// Wait for the clock in specifique state
void waitForClock(int State) {
  while (true) {
    pinClockValue = digitalRead(pinClockIn);
    if (pinClockValue == State) {
      break;
    }
  }
}

// Reed bits from other Arduino
String reedBits() {
    String bits = "";

    while (true) {
        pinIn1Value = digitalRead(pinIn1);
        pinIn2Value = digitalRead(pinIn2);
        pinClockValue = digitalRead(pinClockIn);

        if (pinIn1Value == HIGH && pinIn2Value == LOW) {
            bits += "0"; 
        } else if (pinIn1Value == LOW && pinIn2Value == HIGH) {
            bits += "1";
        } else if (pinIn1Value == LOW && pinIn2Value == LOW) {
            break;
        }

        if (pinClockValue == LOW) {
            waitForClock(HIGH);
        } else if (pinClockValue == HIGH) {
            waitForClock(LOW);
        }
    }

    return bits;    
}

// Loop
void loop() {
  if (Serial.available() > 0){
    serialMessage = Serial.readStringUntil('\n');
    serialMessage.trim();
    sendMessage(serialMessage);  
  }

  pinIn1Value = digitalRead(pinIn1);
  pinIn2Value = digitalRead(pinIn2);
  pinClockValue = digitalRead(pinClockIn);

  if (pinClockValue == HIGH) {
    bitsReceive = reedBits();
    if (bitsReceive.length() > 0) {
      Serial.println(bitsReceive);
    }
  }
}