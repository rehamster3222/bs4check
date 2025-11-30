# этот код создан для теста моих ужасных возможностей))
import requests as r
from bs4 import *


ur = input(f"назови нужную ссылку:  ")
url = (ur)
response = r.get(url)
tt = BeautifulSoup(response.text, "html.parser")
title = tt.find ("title")

if title:
   titlett = title.text
   print ("ЗАГОЛОВОК:  ", titlett)
else:
   print ("пиздец")

while True:
    ur = input(f"назови нужную ссылку:  ")
    url = (ur)
    response = r.get(url)
    tt = BeautifulSoup(response.text, "html.parser")
    title = tt.find ("title")
    
    if title:
        titlett = title.text
        print ("ЗАГОЛОВОК:  ", titlett)
    else:
        print ("пиздец")



















































































