

import RPi.GPIO as GPIO
import time


import sys
import urlopen
import urllib

from time import sleep
# Enter Your API key here
User1API = 'WA4GFV2RWVBWG40M' 

# URL where we will send the data, Don't change it
baseURL1 = 'https://api.thingspeak.com/update?api_key=%s' % User1API



sensor = 13
buzzer = 26
global count
count = 0
GPIO.setmode(GPIO.BCM)
GPIO.setup(sensor,GPIO.IN)
GPIO.setup(buzzer,GPIO.OUT)
GPIO.output(buzzer,False)
GPIO.setwarnings(False)
servoPIN = 5

GPIO.setup(servoPIN, GPIO.OUT)

p = GPIO.PWM(servoPIN, 50) # GPIO 17 for PWM with 50Hz
p.start(2.5) # Initialization 

print("***********Rain Sensor Ready***********")
print(" ")

while True:
         print("---------------------------------")
         i = GPIO.input(sensor)
         print(i)
         conn = baseURL1 + '&field5=%s' % (i)
         request = urllib.request.Request(conn)
         responce = urllib.request.urlopen(request)
         responce.close()
         
         if i==0:
            print("Rain Detected")
            GPIO.output(buzzer,True)
            time.sleep(1)
            GPIO.output(buzzer,False)
            p.ChangeDutyCycle(2.5)
            time.sleep(2)
            print("0")
            p.ChangeDutyCycle(12.5)
            time.sleep(2)
            print("2")
            '''p.ChangeDutyCycle(2.5)
            time.sleep(2)
            print("0")'''
         else:
            print("Rain not Detected")
         time.sleep(1)
