import RPi.GPIO as GPIO
import dht11
import time


import sys
import urlopen
import urllib

from time import sleep
# Enter Your API key here
User1API = 'WA4GFV2RWVBWG40M' 

# URL where we will send the data, Don't change it
baseURL1 = 'https://api.thingspeak.com/update?api_key=%s' % User1API


# initialize GPIO
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

instance = dht11.DHT11(pin=16)
print("**********DHT 11 Sensor Activate************")
while True:
    result = instance.read()
    if result.is_valid():
        a = result.temperature
        print("Enviorment Tempreture:"+str(a))
        conn = baseURL1 + '&field2=%s' % (a)
        request = urllib.request.Request(conn)
        responce = urllib.request.urlopen(request)
        responce.close()
        
        b = result.humidity
        print("Enviorment Humidity:"+str(b))
        conn = baseURL1 + '&field3=%s' % (b)
        request = urllib.request.Request(conn)
        responce = urllib.request.urlopen(request)
        responce.close()
        
        time.sleep(1)
        print("-------------------------------------")
            
    
   
        

                                                           

 
 

