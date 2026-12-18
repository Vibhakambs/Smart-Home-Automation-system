

#Libraries
import RPi.GPIO as GPIO
import time
 
#GPIO Mode (BOARD / BCM)
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

import serial
uart_channel = serial.Serial("/dev/ttyAMA0", baudrate=9600, timeout=2)
data1=" "
data=" "

	
servoPIN = 5
GPIO.setup(servoPIN, GPIO.OUT)
p = GPIO.PWM(servoPIN, 50) # GPIO 17 for PWM with 50Hz
p.start(2.5) # Initialization


buzzer = 19
GPIO.setup(buzzer,GPIO.OUT)
GPIO.output(buzzer,False)


 
if __name__ == '__main__':
    try:
        while True:
            data = uart_channel.readline()
            data = data.decode('utf-8')
            data = data.strip()
            
            print ('Data:-',repr(data))
            
            if (data == 'SA'):
                    print("Servo Out")
                    p.ChangeDutyCycle(2.5)
                    time.sleep(2)
                    print("0")
                    p.ChangeDutyCycle(12.5)
                    time.sleep(2)
                    print("2")
                    '''p.ChangeDutyCycle(2.5)
                    time.sleep(2)
                    print("0")'''
                        
            if (data == 'SI'):
                    print("Servo In")
                    ''' p.ChangeDutyCycle(2.5)
                    time.sleep(2)
                    print("0")'''
                    p.ChangeDutyCycle(12.5)
                    time.sleep(2)
                    print("2")
                    p.ChangeDutyCycle(2.5)
                    time.sleep(2)
                    print("0")
                        
            if (data == 'BO'):
                    print("Bulb On")
                    GPIO.output(buzzer,True)
                        
            if (data == 'BOFF'):
                    print("Bulb off")
                    GPIO.output(buzzer,False)
                        
            
            uart_channel.flush()
            data=" "
            data1=" "

           
                    
            
        
 
        # Reset by pressing CTRL + C
    except KeyboardInterrupt:
        print("Measurement stopped by User")
        GPIO.cleanup()
