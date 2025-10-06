import requests
import json
from tkinter import *
import os
from PIL import Image, ImageTk
import imag

api_key = "efb7aed43bd9db1e48068b51fe72b7b1"

def weatha():
    city_name = mytext.get()
    if city_name == "":
        result_label.config(text="Enter name of city plz")
        return

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric"
    response = requests.get(url)
    data = response.json()  

    if data["cod"] != 200:
        result_label.config(text="no city")
        return
    
    temp = data["main"]["temp"]
    hum = data["main"]["humidity"]
    speed = data["wind"]["speed"]

    result = f"""
    city: {city_name}
    temp: {temp}°C
    Hum: {hum}%
    Speed: {speed} m/s
    """
    result_label.config(text=result)

def open_image_manager():
    new_window = Toplevel(wethear_form)   
    imag.ImageManager(new_window)         

wethear_form = Tk()
wethear_form.title("Weather App")
wethear_form.geometry("600x400")

mylable = Label(wethear_form,text="Weather Tracking", font="helvatica 20 bold")
mylable.pack()

mytext = Entry(wethear_form,width="50")
mytext.pack()

mybutton = Button(
    wethear_form,text="Show Weather",
    fg="white",bg="blue", font="helvatica 15",
    command=weatha
)
mybutton.pack()

result_label = Label(wethear_form, text="", font="helvatica 14", justify=LEFT)
result_label.pack(pady=20)

imgbutton = Button(
    wethear_form,text="Weather image",
    fg="white",bg="blue", font="helvatica 15",
    command=open_image_manager
)
imgbutton.pack()

mainloop()
