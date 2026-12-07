#include <Arduino.h>
#include <WiFi.h>
#include <HTTPClient.h>

bool doorDetected=false;
const char* wifi_name="Wi-fi Name";
const char* wifi_password="Wifi-Password";
const char* serverURL = "http://Server_Ip:5000/door";
unsigned long lastDetectionTime = 0;
const unsigned long cooldown = 300000;


void setup() {
    Serial.begin(115200);
    pinMode(4,OUTPUT);
    pinMode(5,INPUT);
    WiFi.mode(WIFI_STA);
    WiFi.begin(wifi_name,wifi_password);
    while (WiFi.status() != WL_CONNECTED){
      delay(500);
      Serial.println("Connecting...");
    }
    Serial.println("Wifi is Connected");
    Serial.println(WiFi.localIP());

}

void loop() {
  digitalWrite(4,LOW);
  delayMicroseconds(2);
  digitalWrite(4,HIGH);
  delayMicroseconds(10);
  digitalWrite(4,LOW);
  unsigned long Duration=pulseIn(5,HIGH,30000);
  if (Duration==0){
    Serial.println("Measurement Failed");
  }
  else{
    float distance=(Duration * 0.0342)/2;
    Serial.println("Mesafe"+String(distance)+"cm");
  
    if (distance <= 15 && doorDetected==false){
      if (WiFi.status()==WL_CONNECTED){
        HTTPClient http;
        http.begin(serverURL);
        int httpCode = http.POST(String(distance));
        if (httpCode==200){
          String response = http.getString();
          Serial.println("Response: " + response);
          Serial.println("HTTP Code: " + String(httpCode));
          doorDetected=true;
          Serial.println("Kapı Algılandı");
          lastDetectionTime=millis();
          
        }
        else{
          Serial.println("HTTP Error: " + String(httpCode));
        }
        http.end();
      }
      
    }
    else if (distance > 30 && millis() - lastDetectionTime >= cooldown)
    {
      doorDetected=false;
    }
 }   
  delay(100);
  

}