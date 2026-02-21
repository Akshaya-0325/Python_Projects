from tkinter import *
from tkinter import ttk
import requests


def get_data():
    city=city_name.get()
    data=requests.get("https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid=20a01944eda34a13f4a4dcecfff77197").json()
    w_label_1.config(text=data['weather'][0]['main'])
    wb_label_1.config(text=data['weather'][0]['description'])
    temp_label_1.config(text=str(data['main']['temp']-273.15))
    pre_label_1.config(text=data['main']['pressure'])



win=Tk()
win.title("Weather App")
win.config(bg='skyblue')
win.geometry('500x570')

name_label=Label(win,text='Weather App',font=('Times New Roman',30,'bold'),bg='navy',fg='white')
name_label.place(x=25,y=50,height=50,width=450)

city_name=StringVar()
list_name= [
    "Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh",
    "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand",
    "Karnataka", "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur",
    "Meghalaya", "Mizoram", "Nagaland", "Odisha", "Punjab",
    "Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", "Tripura",
    "Uttar Pradesh", "Uttarakhand", "West Bengal" # Note: West Bengal is also a state
]
combo=ttk.Combobox(win,text='select state',values=list_name,font=('Times New Roman',30,'bold'),textvariable=city_name)
combo.place(x=50,y=120,height=50,width=400)

w_label=Label(win,text='Weather Climate',font=('Times New Roman',20),bg='skyblue',fg='navy')
w_label.place(x=25,y=260,height=50,width=210)
w_label_1=Label(win,text='',font=('Times New Roman',20),bg='skyblue',fg='navy')
w_label_1.place(x=250,y=260,height=50,width=210)

wb_label=Label(win,text='Weather Description',font=('Times New Roman',16),bg='skyblue',fg='navy')
wb_label.place(x=25,y=330,height=50,width=210)
wb_label_1=Label(win,text='',font=('Times New Roman',17),bg='skyblue',fg='navy')
wb_label_1.place(x=250,y=330,height=50,width=210)

temp_label=Label(win,text='Temperature',font=('Times New Roman',17),bg='skyblue',fg='navy')
temp_label.place(x=25,y=400,height=50,width=210)
temp_label_1=Label(win,text='',font=('Times New Roman',17),bg='skyblue',fg='navy')
temp_label_1.place(x=250,y=400,height=50,width=210)

pre_label=Label(win,text='Pressure',font=('Times New Roman',17),bg='skyblue',fg='navy')
pre_label.place(x=25,y=470,height=50,width=210)
pre_label_1=Label(win,text='',font=('Times New Roman',17),bg='skyblue',fg='navy')
pre_label_1.place(x=250,y=470,height=50,width=210)

button=Button(win,text='Done',font=('Times New Roman',20,'bold'),bg='navy',fg='white',command=get_data)
button.place(x=200,y=190,height=50,width=100)

win.mainloop()