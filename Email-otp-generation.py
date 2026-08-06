# sending a simple email using python

# smtp : simple mail transfor protocal library
# email otp authentication


import random
import math
import smtplib
digits="0123456789"
OTP=""

for i in range(6):
    OTP += digits[math.floor(random.random()*10)]
otp=OTP+" is your otp"
msg=otp

s=smtplib.SMTP('smtp.gmail.com',587)

s.starttls()
s.login("rafiyakowsar126@gmail.com","wtyh umfx pevh wxzj")
emailid=input("Enter the mail:")
user= "rafiyakowsar126@gmail.com"
s.sendmail(user,emailid,msg)
a=input("enter your otp:")
if a == OTP:
    print("Otp is Corret")
else:
    print("otp is not correct")