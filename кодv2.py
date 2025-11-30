# этот код создан для теста моих ужасных возможностей))
import requests as r
from bs4 import *


ur = input(f"назови нужную ссылку:  ")
url = (ur)
vpr = input(f"1 если head 2 если title:  ")

if vpr == 1:
    response = r.get(url)
    tt = BeautifulSoup(response.text, "html.parser")        
    title = tt.find ("head")
    titlett = title.text
else: 
    vpr = 2
    response = r.get(url)
    tt = BeautifulSoup(response.text, "html.parser")
    title = tt.find("title")
    titlett = title.text

if title:
    titlett = title.text
    
    print ("ХАВАЙ:  ", titlett)
else:
   print ("пиздец")

while True:
    ur = input(f"назови нужную ссылку:  ")
    url = (ur)
    vpr = input(f"1 если head 2 если title:  ")

    if vpr == 1:
        response = r.get(url)
        tt = BeautifulSoup(response.text, "html.parser")        
        title = tt.find ("head")
        titlett = title.text
    else: 
        vpr = 2
        response = r.get(url)
        tt = BeautifulSoup(response.text, "html.parser")
        title = tt.find("title")
        titlett = title.text
    if title:
        titlett = title.text
        print ("ХАВАЙ:  ", titlett)
    else:
        print ("пиздец")


















































































