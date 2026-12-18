import smtplib
from email.message import EmailMessage
import imghdr

Sender_Email = "pdeacoem5@gmail.com"
Reciever_Email = "raigadhshreeman@gmail.com"
Password ='imaiwrkpvmrupjwr'
newMessage = EmailMessage()    #creating an object of EmailMessage class
newMessage['Subject'] =  "Flame Sensor Alert"  #Defining email subject
newMessage['From'] = Sender_Email  #Defining sender email
newMessage['To'] = Reciever_Email  #Defining reciever email


import requests 
api_address = "http://api.openweathermap.org/data/2.5/weather?appid=0c42f7f6b53b244c78a418f4f181282a&q="
        
import json
location_req_url='http://api.ipstack.com/2401:4900:5039:4b15:7e45:5534:75:3d5?access_key=f5ebf0974241e6218f17ad8737d77286'
r = requests.get(location_req_url)
location_obj = json.loads(r.text)
        
lat = location_obj['latitude']
lon = location_obj['longitude']
latitude = lat
longitude = lon
print(str(latitude))
print(str(longitude))


newMessage.set_content('Hi, Flame Sensor Detected ... \n Here I attached  location: \n Latitude is:'+str(latitude)+'\n Langitude is:'+str(longitude)) #Defining email body
with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
    
    smtp.login(Sender_Email, Password)              
    smtp.send_message(newMessage)
