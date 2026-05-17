from customtkinter import *
import requests 

set_appearance_mode("light")

window = CTk(fg_color="#FFEEB7")
window.title("Погода")
window.geometry("350x420")


def weather():
    city = entry.get()

    if city == "":
        info.configure(text="Введіть місто!")
        return
    try:
        data = requests.get(f"https://wttr.in/{city}?format=j1").json()

        now = data["current_condition"][0]

        temp = now["temp_C"]
        wind = now["windspeedKmph"]
        desc = now["weatherDesc"][0]["value"]

        city_label.configure(text=city.upper())
        temp_label.configure(text=temp + "°C")
        info.configure(text=f"{desc}\nВітер: {wind} км/год")

    except:
        info.configure(text="Помилка!") 

CTkLabel(window, text="Погода", font=("Arial",24,"bold")).pack(pady=15)

entry = CTkEntry(window, width= 220, placeholder_text="Введіть місто",
                 height=40,corner_radius=10,border_width=5,border_color="#7782B4",
                 fg_color="#A5A2D1",text_color="#FFFFFF",placeholder_text_color="#3B4066",
                 font=("Arial",20,"bold"))
entry.pack(pady=10)

CTkButton(window, text="Пошук", command=weather,fg_color="#A1ADE2",
          border_width=5, border_color="#4A4E86",height=40,width=170,
          corner_radius=10,hover_color="#899DDD",font=("Arial",20,"bold"),
          text_color="#FFFFFF").pack(pady=10,)

city_label = CTkLabel(window, text="Місто", font=("Arial",20,"bold"))
city_label.pack(pady=15)

temp_label = CTkLabel(window, text="--°C", font=("Arial",40,"bold"))
temp_label.pack(pady=10)

info = CTkLabel(window, text="Введіть назву міста",font=("Century",18,"bold"))
info.pack(pady=10)
window.mainloop()