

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


sensor = 20
buzzer = 26
global count
count = 0
GPIO.setmode(GPIO.BCM)
GPIO.setup(sensor,GPIO.IN)
GPIO.setup(buzzer,GPIO.OUT)
GPIO.output(buzzer,False)


print("***********Flame Sensor Ready***********")
print(" ")

while True:
         print("---------------------------------")
         i = GPIO.input(sensor)
         print(i)
         conn = baseURL1 + '&field6=%s' % (i)
         request = urllib.request.Request(conn)
         responce = urllib.request.urlopen(request)
         responce.close()
         
         if i==0:
            print("Flame Detected")
            
            
            GPIO.output(buzzer,True)
            time.sleep(1)
            GPIO.output(buzzer,False)
            import flame_mail
         else:
            print("Flame not Detected")
         time.sleep(1)

