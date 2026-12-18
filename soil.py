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



sensor = 12
buzzer =6
global count
count = 0
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)
GPIO.setup(sensor,GPIO.IN)
GPIO.setup(buzzer,GPIO.OUT)
GPIO.output(buzzer,True)



print("***********Soil Sensor Ready***********")
print(" ")

while True:
         print("---------------------------------")
         i = GPIO.input(sensor)
         print(i)
         conn = baseURL1 + '&field1=%s' % (i)
         request = urllib.request.Request(conn)
         responce = urllib.request.urlopen(request)
         responce.close()
         
         if i==1:
            print("Water not moisture Detected")
            
            GPIO.output(buzzer,False)
            time.sleep(1)
            GPIO.output(buzzer,True)
            import soil_mail
         else:
            print("Water moisture  Detected")
         time.sleep(1)


