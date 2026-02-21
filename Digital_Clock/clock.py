from tkinter import * #used to create GUI (windows, labels, buttons)
import datetime #used to get current system date and time


def date_time():
    time=datetime.datetime.now() #Fetches current system date & time
    hour=time.strftime('%I')
    min=time.strftime('%M')
    sec=time.strftime('%S')
    am=time.strftime('%p')
    date=time.strftime("%d")
    month=time.strftime("%m")
    year=time.strftime("%y")
    day=time.strftime("%a")[:4]

#.config() changes label text dynamically. This is what makes the clock update live

    label_hr.config(text=hour)
    label_min.config(text=min)
    label_sec.config(text=sec)
    label_am.config(text=am)
    label_hr.after(200,date_time) #.after(200, date_time): Calls date_time() again after 200 milliseconds. Creates an infinite update loop. Without freezing the GUI. This is how the clock keeps running.
    label_date.config(text=date)
    label_mon.config(text=month)
    label_year.config(text=year)
    label_day.config(text=day)


clock=Tk() #creates main application window
clock.title("****** Digital Clock ******")
clock.geometry('1000x500')  #width x height
clock.config(bg='beige')

label_hr=Label(clock,text='00',font=("Times New Roman",60,"bold"),
               bg='navy',fg='white')
label_hr.place(x=120,y=50,height=110,width=100)
label_hr_txt=Label(clock,text='Hour',font=("Times New Roman",20,"bold"),
               bg='navy',fg='white')
label_hr_txt.place(x=120,y=190,height=40,width=100)


label_min=Label(clock,text='00',font=("Times New Roman",60,"bold"),
               bg='navy',fg='white')
label_min.place(x=340,y=50,height=110,width=100)
label_min_txt=Label(clock,text='Min.',font=("Times New Roman",20,"bold"),
               bg='navy',fg='white')
label_min_txt.place(x=340,y=190,height=40,width=100)


label_sec=Label(clock,text='00',font=("Times New Roman",60,"bold"),
               bg='navy',fg='white')
label_sec.place(x=560,y=50,height=110,width=100)
label_sec_txt=Label(clock,text='Sec.',font=("Times New Roman",20,"bold"),
               bg='navy',fg='white')
label_sec_txt.place(x=560,y=190,height=40,width=100)


label_am=Label(clock,text='00',font=("Times New Roman",50,"bold"),
               bg='navy',fg='white')
label_am.place(x=780,y=50,height=110,width=100)
label_am_txt=Label(clock,text='AM/PM',font=("Times New Roman",20,"bold"),
               bg='navy',fg='white')
label_am_txt.place(x=780,y=190,height=40,width=100)


label_date=Label(clock,text='00',font=("Times New Roman",60,"bold"),
               bg='navy',fg='white')
label_date.place(x=120,y=270,height=110,width=100)
label_date_txt=Label(clock,text='Date',font=("Times New Roman",20,"bold"),
               bg='navy',fg='white')
label_date_txt.place(x=120,y=410,height=40,width=100)

label_mon=Label(clock,text='00',font=("Times New Roman",60,"bold"),
               bg='navy',fg='white')
label_mon.place(x=340,y=270,height=110,width=100)
label_mon_txt=Label(clock,text='Month',font=("Times New Roman",20,"bold"),
               bg='navy',fg='white')
label_mon_txt.place(x=340,y=410,height=40,width=100)

label_year=Label(clock,text='00',font=("Times New Roman",60,"bold"),
               bg='navy',fg='white')
label_year.place(x=560,y=270,height=110,width=100)
label_year_txt=Label(clock,text='Year',font=("Times New Roman",20,"bold"),
               bg='navy',fg='white')
label_year_txt.place(x=560,y=410,height=40,width=100)

label_day=Label(clock,text='00',font=("Times New Roman",35,"bold"),
               bg='navy',fg='white')
label_day.place(x=780,y=270,height=110,width=120)
label_day_txt=Label(clock,text='Day',font=("Times New Roman",15,"bold"),
               bg='navy',fg='white')
label_day_txt.place(x=780,y=410 ,height=40,width=120)


date_time() #Calls function once. Starts the recursive .after() loop. Without this, clock will not update

clock.mainloop()