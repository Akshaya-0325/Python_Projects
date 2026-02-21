import random
import time
import datetime
from tkinter import *
from tkinter import ttk
import tkinter.messagebox
import sqlite3



class Medicine:
    def __init__(self,root):
        self.root=root
        self.root.title("Medicine Stock")
        self.root.geometry('1700x900+0+0')
        self.root.configure(background='lightgray')

        
        MedId=StringVar()
        MedName=StringVar()
        Company=StringVar()
        Quantity=StringVar()
        Price=StringVar()
        MfgDate=StringVar()
        ExpDate=StringVar()
        Batchno=StringVar()

        def exit_btn():
             exit_bt=tkinter.messagebox.askyesno("Medicine Management System","Are you sure you want to exit?")
             if exit_bt>0:
                root.destroy()
                return
             
        def reset_btn():
            MedId.set("")
            MedName.set("")
            Company.set("")
            Quantity.set("")
            Price.set("")
            MfgDate.set("")
            ExpDate.set("")
            Batchno.set("")
            return
        
        def delete_btn():
            MedId.set("")
            MedName.set("")
            Company.set("")
            Quantity.set("")
            Price.set("")
            MfgDate.set("")
            ExpDate.set("")
            Batchno.set("")
            TextPrescriptionData.delete("1.0",END)
            return
        
        def generate_id():
            MedId.set(str(random.randint(10000, 99999)))


        # def fetch_data(self):
        #     self.table.delete(*self.table.get_children())
        #     self.cursor.execute("SELECT * FROM medicine_stock")
        #     for row in self.cursor.fetchall():
        #         self.table.insert("", END, values=row[1:])
        
        def Add_btn(self):
            generate_id()
            TextPrescriptionData.insert(END,
            "{:<12}{:<10}{:<20}{:<18}{:<10}{:<10}{:<10}{:<15}\n".format(
                MedId.get(),MedName.get(),Company.get(),Quantity.get(),Price.get(),MfgDate.get(),ExpDate.get(),Batchno.get()))
            # if self.MedName.get()=="":
            #     tkinter.messagebox("Error","Medicine Name Required")
            #     return
            # self.MedId.set(str(random.randint(10000,99999)))
            # today=datetime.date.today().strftime('%d/%m/%Y')

            # self.cursor.execute("""
            #      INSERT INTO medicine_stock VALUES (NULL,?,?,?,?,?,?,?,?) """,
            #      (today,
            #     self.med_id.get(),
            #     self.name.get(),
            #     self.company.get(),
            #     self.batch.get(),
            #     self.qty.get(),
            #     self.price.get(),
            #     self.expiry.get()
            #       ))
            # self.conn.commit()
            # self.fetch_data()
            # self.reset()
        


        title=Label(self.root,text="Medicine Stock",font=('monospace corsiva',42,'bold'),bd=5,
                    relief=GROOVE,bg='#b7d8d6',fg='black')
        title.pack(side=TOP,fill=X)

        Manage_Frame=Frame(self.root,width=1510,height=250,bd=5,relief=RIDGE,bg='#789e9e')
        Manage_Frame.place(x=15,y=80)

        Buttons_Frame=Frame(self.root,width=1510,height=55,bd=5,relief=RIDGE,bg='#eef3db')
        Buttons_Frame.place(x=150,y=225)

        Data_Frame=Frame(self.root,width=1510,height=350,bd=5,relief=RIDGE,bg='#789e9e')
        Data_Frame.place(x=10,y=300)

        Data_Framedata=LabelFrame(Data_Frame,width=1050,text='Medicine Details',
                                  font=('arial',12,'italic bold'),height=390,bd=7,relief=RIDGE,bg='#b7d8d6')
        Data_Framedata.pack(side=LEFT)

        MedIdlbl=Label(Manage_Frame,text='Medicine Id',font=('arial',12,'bold'),bg='#789e9e',width=25)
        MedIdlbl.grid(row=0,column=0)
        MedIdtxt=Entry(Manage_Frame,font=('arial',12,'bold'),width=20,state=DISABLED,textvariable=MedId)
        MedIdtxt.grid(row=0,column=1,padx=10,pady=5,sticky=E)

        MedNamelbl=Label(Manage_Frame,text='Medicine Name',font=('arial',12,'bold'),bg='#789e9e',width=25)
        MedNamelbl.grid(row=0,column=2)
        MedNametxt=Entry(Manage_Frame,font=('arial',12,'bold'),width=20,textvariable=MedName)
        MedNametxt.grid(row=0,column=3,padx=10,pady=5,sticky=E)

        Companylbl=Label(Manage_Frame,text='Company',font=('arial',12,'bold'),bg='#789e9e',width=25)
        Companylbl.grid(row=0,column=4)
        Companytxt=Entry(Manage_Frame,font=('arial',12,'bold'),width=20,textvariable=Company)
        Companytxt.grid(row=0,column=5,padx=10,pady=5,sticky=E)
 
        Quantitylbl=Label(Manage_Frame,text='Quantity',font=('arial',12,'bold'),bg='#789e9e',width=25)
        Quantitylbl.grid(row=1,column=0)
        Quantitytxt=Entry(Manage_Frame,font=('arial',12,'bold'),width=20,textvariable=Quantity)
        Quantitytxt.grid(row=1,column=1,padx=10,pady=5,sticky=E)

        Pricelbl=Label(Manage_Frame,text='Price',font=('arial',12,'bold'),bg='#789e9e',width=25)
        Pricelbl.grid(row=1,column=2)
        Pricetxt=Entry(Manage_Frame,font=('arial',12,'bold'),width=20,textvariable=Price)
        Pricetxt.grid(row=1,column=3,padx=10,pady=5,sticky=E)

        MfgDatelbl=Label(Manage_Frame,text='Mfg Date',font=('arial',12,'bold'),bg='#789e9e',width=25)
        MfgDatelbl.grid(row=1,column=4)
        MfgDatetxt=Entry(Manage_Frame,font=('arial',12,'bold'),width=20,textvariable=MfgDate)
        MfgDatetxt.grid(row=1,column=5,padx=10,pady=5,sticky=E)

        ExpDatelbl=Label(Manage_Frame,text='Exp Date',font=('arial',12,'bold'),bg='#789e9e',width=25)
        ExpDatelbl.grid(row=2,column=0)
        ExpDatetxt=Entry(Manage_Frame,font=('arial',12,'bold'),width=20,textvariable=ExpDate)
        ExpDatetxt.grid(row=2,column=1,padx=10,pady=5,sticky=E)

        Batchnolbl=Label(Manage_Frame,text='Batch No',font=('arial',12,'bold'),bg='#789e9e',width=25)
        Batchnolbl.grid(row=2,column=2)
        Batchnotxt=Entry(Manage_Frame,font=('arial',12,'bold'),width=20,textvariable=Batchno)
        Batchnotxt.grid(row=2,column=3,padx=10,pady=5,sticky=E)

        TextPrescriptionData=Text(Data_Framedata,font=('Courier New',10,'bold'),width=190,height=15)
        TextPrescriptionData.grid(row=1,column=0,padx=5,pady=5)
        TextPrescriptionData.insert(END,
        "{:<12}{:<10}{:<20}{:<18}{:<10}{:<10}{:<10}{:<15}\n".format(
        "Date","Med ID","Medicine Name","Company",
        "Batch","Qty","Price","Expiry"))

        AddBtn=Button(Buttons_Frame,text='Add Medicine',bg='#fa615a',activebackground='#cc6686',
                               font=('arial',15,'bold'),width=20,command=Add_btn)
        AddBtn.grid(row=0,column=1,padx=13)

        ResetBtn=Button(Buttons_Frame,text='Reset',bg='#fa615a',activebackground='#cc6686',
                               font=('arial',15,'bold'),width=20,command=reset_btn)
        ResetBtn.grid(row=0,column=2,padx=13)

        DeleteBtn=Button(Buttons_Frame,text='Delete',bg='#fa615a',activebackground='#cc6686',
                               font=('arial',15,'bold'),width=20,command=delete_btn)
        DeleteBtn.grid(row=0,column=3,padx=13)

        ExitBtn=Button(Buttons_Frame,text='Exit',bg='#fa615a',activebackground='#cc6686',
                               font=('arial',15,'bold'),width=20,command=exit_btn)
        ExitBtn.grid(row=0,column=4,padx=13)

    # def db_connect(self):
    #     self.conn=sqlite3.connect('medicine.db')
    #     self.cursor=self.conn.cursor()
    #     self.cursor.execute("""
    #        CREATE TABLE IF NOT EXISTS medicine_stock(
    #           id INTEGER PRIMARY KEY AUTOINCREMENT,
    #           date TEXT,
    #           med_id TEXT,
    #           name TEXT,       
    #           company TEXT,             
    #           batch TEXT,             
    #           qty TEXT,            
    #           price REAL,             
    #           expiry TEXT
    #      )
    #   """)
    #     self.conn.commit()


if __name__=="__main__":
    root=Tk()
    app=Medicine(root)
    root.mainloop()