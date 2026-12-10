import datetime as dt
import requests as req

d=dt.datetime.now()
city=input('ENTER YOUR CITY-')
url=(f'https://wttr.in/{city}?format=3')

op=req.get(url=url)
check=op.status_code
if check==200:
    print(op.text)
    print('TODAYS DATE/TIME-',d)
else:
    print('try again')
