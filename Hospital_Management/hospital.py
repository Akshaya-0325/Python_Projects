import random
import time
import datetime
from tkinter import *
from tkinter import ttk
import tkinter.messagebox

def main():
    root=Tk() # creates main application window
    app=windows1(root) #firstly we create an object for windows1 class and then the main application window runs as per the windows1 class
    root.mainloop()

class windows1: #this class mainly builds login screen+dashboard buttons
    def __init__(self,master):
        self.master=master  #master refers to root window
        self.master.title("Pharmacy Management System")
        self.master.geometry('1350x750+0+0')
        self.frame=Frame(self.master) #creates a container frame inside this window
        self.frame.pack()  #all widgets are placed inside this frame


        self.Username=StringVar() #StringVar() is a tkinter variable class used to store and retrieve user input from Entry boxes
        self.Password=StringVar()

        self.LabelTitle=Label(self.frame,text="       Pharmacy Management System      ",font=("arial",40,"bold"),
                              bd=10,relief="sunken")
        self.LabelTitle.grid(row=0,column=0,columnspan=2,pady=20)

        self.Loginframe1=Frame(self.frame,width=1000,height=300,bd=10,relief='groove')
        self.Loginframe1.grid(row=1,column=0)

        self.Loginframe2=Frame(self.frame,width=1000,height=100,bd=10,relief='groove')
        self.Loginframe2.grid(row=2,column=0,pady=15)

        self.Loginframe3=Frame(self.frame,width=1000,height=200,bd=10,relief='groove')
        self.Loginframe3.grid(row=6,column=0,pady=5)

        self.button_reg=Button(self.Loginframe3,text="  Patient registration",state=DISABLED,font=("arial",15,"bold"),
                               command=self.Registration_window)
        self.button_reg.grid(row=0,column=0,padx=10,pady=10)
      
        self.button_hosp=Button(self.Loginframe3,text=" Hospital Management ",state=DISABLED,font=("arial",15,"bold"),
                               command=self.Hospital_window)
        self.button_hosp.grid(row=0,column=1,padx=10,pady=10)

        self.button_Dr_apt=Button(self.Loginframe3,text="  Doctor Appointment ",state=DISABLED,font=("arial",15,"bold"),
                               command=self.Doc_Appoint_window)
        self.button_Dr_apt.grid(row=1,column=0,padx=10,pady=10)

        self.button_med_stock=Button(self.Loginframe3,text="  Medicine Stock ",state=DISABLED,font=("arial",15,"bold"),
                               command=self.Medicine_stock)
        self.button_med_stock.grid(row=1,column=1,padx=10,pady=10)

     
        self.Labelusername=Label(self.Loginframe1,text="User name",font=("arial",20,"bold"),bd=3)
        self.Labelusername.grid(row=0,column=0)

        self.textusername=Entry(self.Loginframe1,font=("arial",20,"bold"),textvariable=self.Username)
        self.textusername.grid(row=0,column=1,padx=40,pady=15)

        self.Labelpassword=Label(self.Loginframe1,text="Password",font=("arial",20,"bold"),bd=3)
        self.Labelpassword.grid(row=1,column=0)

        self.textpassword=Entry(self.Loginframe1,font=("arial",20,"bold"),show='*',textvariable=self.Password)
        self.textpassword.grid(row=1,column=1,padx=40,pady=15)

        self.button_login=Button(self.Loginframe2,text="Login",width=20,font=("arial",18,"bold"),
                                 command=self.login_system)
        self.button_login.grid(row=0,column=0,padx=10,pady=10)

        self.button_reset=Button(self.Loginframe2,text="Reset",width=20,font=("arial",18,"bold"),
                                 command=self.reset_btn)
        self.button_reset.grid(row=0,column=3,padx=10,pady=10)
        
        self.button_exit=Button(self.Loginframe2,text="Exit",width=20,font=("arial",18,"bold"),
                                command=self.exit_btn)
        self.button_exit.grid(row=0,column=6,padx=10,pady=10)
        
     
    def login_system(self):
        user=self.Username.get() #recieves input from entry fields
        pwd=self.Password.get()

        if (user==str("akhi") and pwd==str("2005")):
            self.button_reg.config(state=NORMAL)
            self.button_hosp.config(state=NORMAL)
            self.button_Dr_apt.config(state=NORMAL)
            self.button_med_stock.config(state=NORMAL)
        else:
            tkinter.messagebox.askyesno("Pharmacy Management System","You have entered an invalid username/password")
            self.button_reg.config(state=DISABLED)
            self.button_hosp.config(state=DISABLED)
            self.button_Dr_apt.config(state=DISABLED)
            self.button_med_stock.config(state=DISABLED)

            self.Username.set("")
            self.Password.set("")
            self.textusername.focus()

    def reset_btn(self):
        self.button_reg.config(state=DISABLED)
        self.button_hosp.config(state=DISABLED)
        self.button_Dr_apt.config(state=DISABLED)
        self.button_med_stock.config(state=DISABLED)
        #because when we will reset we havent given correct user name and pwd
        self.Username.set("")
        self.Password.set("")
        self.textusername.focus()

    def exit_btn(self):
        self.exit_btn=tkinter.messagebox.askyesno("Pharmacy Management System","Are you sure you want to exit?")
        if self.exit_btn>0:
            self.master.destroy()
            return
        

    #these functions helps to open a new independent window by keeping the main window open
    def Registration_window(self):
        self.newWindow=Toplevel(self.master)
        self.app=Registration(self.newWindow)

    def Hospital_window(self):
        self.newWindow=Toplevel(self.master)
        self.app=Hospital(self.newWindow)

    def Doc_Appoint_window(self):
        self.newWindow=Toplevel(self.master)
        self.app=Doctor(self.newWindow)

    def Medicine_stock(self):
        self.newWindow=Toplevel(self.master)
        self.app=Medicine(self.newWindow)


class Registration:
    def __init__(self,root):
        self.root=root
        self.root.title("Patient Registration System")
        self.root.geometry("1350x750+0+0")
        self.root.configure(background="black")


        Date_of_Registration=StringVar()
        Date_of_Registration.set(time.strftime("%d/%m/%y"))  #automatically sets the current date
        Ref=StringVar()
        Mobile_no=StringVar()
        Address=StringVar()
        Firstname=StringVar()
        Lastname=StringVar()
        pincode=StringVar()
        Gender=StringVar()

        #this var1,2,3,4,5 are for combobox
        var1=StringVar()
        var2=StringVar()
        var3=StringVar()
        var4=StringVar()
        var5=IntVar()

        Membership=StringVar()
        Membership.set("0") #when membership checkbox is unclicked or reset has been done it will automatically set as 0

        def exit_btn():
            exit_btn=tkinter.messagebox.askyesno("Member Registration Form","Are you sure you want to exit?")
            if exit_btn>0:
                root.destroy()
            else:
                self.newWindow=Toplevel(self.master)
                self.app=Registration(self.newWindow)
                return

        def reset_btn():
            Firstname.set("")
            Ref.set("")
            Mobile_no.set("")
            pincode.set("")
            Address.set("")
            Lastname.set("")
            var1.set("")
            var2.set("")
            var3.set("")
            var4.set("")
            var5.set(0)
            Membership.set("0")
            member_gendercmb.current(0)
            member_idproofcmb.current(0)
            member_memtypecmb.current(0)
            member_paywithcmb.current(0)
            member_membershiptxt(state=DISABLED)

        def reeesebtn():
            reeesebtn=tkinter.messagebox.askokcancel("Member Registration Form","You want to add as new record")
            if reeesebtn>0:
                reset_btn()
            elif reeesebtn<=0:
                reset_btn()
                detail_labeltxt.delete("1.0",END)
                return 
        
        def Reference_number(): #generates random refernce number
            ran_num=random.randint(10000,999999)
            randomNumber=str(ran_num)
            Ref.set(randomNumber)

        def membership_fees(): #• Checkbox checked → enables fee entry  • Checkbox unchecked → disables it
            if var5.get()==1:
                member_membershiptxt.configure(state=NORMAL)
                item=float(15000) #random price of membership plan
                Membership.set(str(item)+'Rs')
            elif var5.get()==0:
                member_membershiptxt.configure(state=DISABLED)
                Membership.set("0")
       
        def Reciept():
            Reference_number()
            # detail_labeltxt.insert(END,"\t"+Date_of_Registration.get()+"     \t"+Ref.get()+"    \t\t"+
            # Firstname.get()+"\t"+Lastname.get()+"    \t"+Mobile_no.get()+"\t"+
            # "\t"+Address.get()+"\t\t"+pincode.get()+"\t\t"+member_gendercmb.get()+
            # "\t\t"+Membership.get()+"\n")
            detail_labeltxt.insert(END,"{:<12}{:<10}{:<12}{:<12}{:<14}{:<18}{:<10}{:<10}{:<12}\n".format(Date_of_Registration.get(),
            Ref.get(),Firstname.get(),Lastname.get(),Mobile_no.get(),Address.get(),
            pincode.get(),member_gendercmb.get(),Membership.get()))




        title=Label(self.root,text='Member Registration Form',font=("monotype corsiva",30,"bold"),bd=5,
                    relief=GROOVE,bg='#E6005C',fg='#000000')
        title.pack(side=TOP,fill=X)

        Manage_Frame=Frame(self.root,bd=4,relief=RIDGE,bg='#001a66')
        Manage_Frame.place(x=20,y=63,width=450,height=630)
          
        Cus_title=Label(Manage_Frame,text='          Customer Details ',font=("arial",20,'bold'),bg='#081a66',fg='white')
        Cus_title.grid(row=0,columnspan=2,pady=5)

        member_datelbl=Label(Manage_Frame,text="   Date  ",font=("arial",15,'bold'),bg='#001a66',fg='white')
        member_datelbl.grid(row=1,column=0,pady=5,padx=10,sticky='w')

        member_datetxt=Entry(Manage_Frame,font=("arial",15,'bold'),textvariable=Date_of_Registration)
        member_datetxt.grid(row=1,column=1,pady=5,padx=10,sticky='w')
        
        member_reflbl=Label(Manage_Frame,text='Reference Id',font=('arial',15,'bold'),bg='#001a66',fg='white')
        member_reflbl.grid(row=2,column=0,padx=10,pady=5,sticky='w')

        member_reftxt=Entry(Manage_Frame,font=("arial",15,'bold'),state=DISABLED,textvariable=Ref)
        member_reftxt.grid(row=2,column=1,pady=5,padx=10,sticky='w')
#
        member_fnamelbl=Label(Manage_Frame,text='First Name',font=('arial',15,'bold'),bg='#001a66',fg='white')
        member_fnamelbl.grid(row=3,column=0,padx=10,pady=5,sticky='w')

        member_fnametxt=Entry(Manage_Frame,font=("arial",15,'bold'),textvariable=Firstname)
        member_fnametxt.grid(row=3,column=1,pady=5,padx=10,sticky='w')

        member_lnamelbl=Label(Manage_Frame,text='Last Name',font=('arial',15,'bold'),bg='#001a66',fg='white')
        member_lnamelbl.grid(row=4,column=0,padx=10,pady=5,sticky='w')

        member_lnametxt=Entry(Manage_Frame,font=("arial",15,'bold'),textvariable=Lastname)
        member_lnametxt.grid(row=4,column=1,pady=5,padx=10,sticky='w')

        member_mobilelbl=Label(Manage_Frame,text='Mobile Number',font=('arial',15,'bold'),bg='#001a66',fg='white')
        member_mobilelbl.grid(row=5,column=0,padx=10,pady=5,sticky='w')

        member_mobiletxt=Entry(Manage_Frame,font=("arial",15,'bold'),textvariable=Mobile_no)
        member_mobiletxt.grid(row=5,column=1,pady=5,padx=10,sticky='w')

        member_addlbl=Label(Manage_Frame,text='Address',font=('arial',15,'bold'),bg='#001a66',fg='white')
        member_addlbl.grid(row=6,column=0,padx=10,pady=5,sticky='w')

        member_addtxt=Entry(Manage_Frame,font=("arial",15,'bold'),textvariable=Address)
        member_addtxt.grid(row=6,column=1,pady=5,padx=10,sticky='w')

        member_pinlbl=Label(Manage_Frame,text='Pincode',font=('arial',15,'bold'),bg='#001a66',fg='white')
        member_pinlbl.grid(row=7,column=0,padx=10,pady=5,sticky='w')

        member_pintxt=Entry(Manage_Frame,font=("arial",15,'bold'),textvariable=pincode)
        member_pintxt.grid(row=7,column=1,pady=5,padx=10,sticky='w')

        member_genderlbl=Label(Manage_Frame,text='Gender',font=('arial',15,'bold'),bg='#001a66',fg='white')
        member_genderlbl.grid(row=8,column=0,padx=10,pady=5,sticky='w')

        member_gendercmb=ttk.Combobox(Manage_Frame,text=var3,state='readonly',font=("arial",15,'bold'),width=19)
        member_gendercmb['values']=("","Male","Female","Others")
        member_gendercmb.current(0) #when nothing it will be set as empty which we have given at index 0
        member_gendercmb.grid(row=8,column=1,padx=10,pady=5,sticky='w')
  
        member_idprooflbl=Label(Manage_Frame,text='ID Proof',font=('arial',15,'bold'),bg='#001a66',fg='white')
        member_idprooflbl.grid(row=9,column=0,padx=10,pady=5,sticky='w')

        member_idproofcmb=ttk.Combobox(Manage_Frame,text=var4,state='readonly',font=("arial",15,'bold'),width=19)
        member_idproofcmb['values']=("","Aadhar Card","Passport","Driving License","Pan Card","Student Id")
        member_idproofcmb.current(0) #when nothing it will be set as empty which we have given at index 0
        member_idproofcmb.grid(row=9,column=1,padx=10,pady=5,sticky='w')
 
        member_memtypelbl=Label(Manage_Frame,text='Member Type',font=('arial',15,'bold'),bg='#001a66',fg='white')
        member_memtypelbl.grid(row=10,column=0,padx=10,pady=5,sticky='w')

        member_memtypecmb=ttk.Combobox(Manage_Frame,text=var2,state='readonly',font=("arial",15,'bold'),width=19)
        member_memtypecmb['values']=("","Ayushman Card","Insurance","Pay Immediatley","Pay when Leaving")
        member_memtypecmb.current(0) #when nothing it will be set as empty which we have given at index 0
        member_memtypecmb.grid(row=10,column=1,padx=10,pady=5,sticky='w')

        member_paywithlbl=Label(Manage_Frame,text='Payment Mode',font=('arial',15,'bold'),bg='#001a66',fg='white')
        member_paywithlbl.grid(row=11,column=0,padx=10,pady=5,sticky='w')

        member_paywithcmb=ttk.Combobox(Manage_Frame,text=var1,state='readonly',font=("arial",15,'bold'),width=19)
        member_paywithcmb['values']=("","Cash","Debit","Credit","Phonepe")
        member_paywithcmb.current(0) #when nothing it will be set as empty which we have given at index 0
        member_paywithcmb.grid(row=11,column=1,padx=10,pady=5,sticky='w')

        member_membership=Checkbutton(Manage_Frame,text="Membership Fees",variable=var5,onvalue=1,
                                      offvalue=0,font=("arial",15,'bold'),bg='#001a66',fg='white',command=membership_fees)
        member_membership.grid(row=12,column=0,sticky='w')
        member_membershiptxt=Entry(Manage_Frame,font=('arial',15,'bold'),state=DISABLED,justify=RIGHT,textvariable=Membership)
        member_membershiptxt.grid(row=12,column=1,padx=10,pady=5,sticky='w')

        detail_frame=Frame(self.root,relief=RIDGE,bg='#001a66')
        detail_frame.place(x=500,y=63,width=820,height=630)

        # detail_label=Label(detail_frame,font=('arial',11,'bold'),pady=10,padx=2,width=95,
        #                    text="\tDate\t Ref Id\t Firstname    Lastname    Mobile No    Address     Pincode    Gender    Membership")
        detail_label=Label(detail_frame,font=('Courier New',10,'bold'),pady=10,padx=2,bg='#001a66',fg='white',
        text="{:<12}{:<10}{:<12}{:<12}{:<14}{:<18}{:<10}{:<10}{:<12}".format(
        "Date", "Ref ID", "First Name", "Last Name",
        "Mobile No", "Address", "Pincode", "Gender", "Membership"))
        detail_label.grid(row=0,column=0,columnspan=4,sticky='w')
        detail_labeltxt=Text(detail_frame,width=123,height=34,font=('Courier New',10))
        detail_labeltxt.grid(row=1,column=0,columnspan=4)

        # add button in detail frame
        receiptbtn=Button(detail_frame,padx=15,bd=5,font=("arial",12,'bold'),
                          bg='#ff9966',width=20,text='Receipt',command=Reciept)
        receiptbtn.grid(row=2,column=0)

        resetbtn=Button(detail_frame,padx=15,bd=5,font=("arial",12,'bold'),
                          bg='#ff9966',width=20,text='Reset',command=reeesebtn)
        resetbtn.grid(row=2,column=1)

        exitbtn=Button(detail_frame,padx=15,bd=5,font=("arial",12,'bold'),
                          bg='#ff9966',width=20,text='Exit',command=exit_btn)
        exitbtn.grid(row=2,column=2)

class Hospital:
    def __init__(self,root):
        self.root=root
        self.root.title("Patient Registration System")
        self.root.geometry("1350x750+0+0")
        self.root.configure(background="black")


        Date_of_Registration=StringVar()
        Date_of_Registration.set(time.strftime('%d/%m/%y'))
        Ref=StringVar()
        cmbTabletNames=StringVar()
        HospitalCode=StringVar()
        Number_of_Tablets=StringVar()
        Lot=StringVar()
        IssuedDate=StringVar()
        ExpiryDate=StringVar()
        DailyDose=StringVar()
        SideEffects=StringVar()
        MoreInfo=StringVar()
        StorageAdvice=StringVar()
        Medication=StringVar()
        PatientId=StringVar()
        PatientNHnumver=StringVar()
        PatientName=StringVar()
        DateofBirth=StringVar()
        PatientAddress=StringVar()
        NHSnumber=StringVar()


        def exit_btn():
             exit_btn=tkinter.messagebox.askyesno("Hospital Management System","Are you sure you want to exit?")
             if exit_btn>0:
                root.destroy()
                return

        def delete_btn():
            Ref.set("")
            cmbTabletNames.set("")
            HospitalCode.set("")
            Number_of_Tablets.set("")
            Lot.set("")
            IssuedDate.set("")
            ExpiryDate.set("")
            DailyDose.set("")
            SideEffects.set("")
            MoreInfo.set("")
            StorageAdvice.set("")
            Medication.set("")
            PatientId.set("")
            PatientNHnumver.set("")
            PatientName.set("")
            DateofBirth.set("")
            PatientAddress.set("")
            NHSnumber.set("")
            TextPrescription.delete("1.0",END)
            TextPrescriptionData.delete("1.0",END)
            return

        def reset_btn():
            Ref.set("")
            cmbTabletNames.set("")
            HospitalCode.set("")
            Number_of_Tablets.set("")
            Lot.set("")
            IssuedDate.set("")
            ExpiryDate.set("")
            DailyDose.set("")
            SideEffects.set("")
            MoreInfo.set("")
            StorageAdvice.set("")
            Medication.set("")
            PatientId.set("")
            PatientNHnumver.set("")
            PatientName.set("")
            DateofBirth.set("")
            PatientAddress.set("")
            NHSnumber.set("")
            TextPrescription.delete("1.0",END)
            return
        
        def Reference_num():
            ranNum=random.randint(10000,99999)
            randomNumber=str(ranNum)
            Ref.set(randomNumber)
        
        def prescriptiondatafunc():
            Reference_num()
            # TextPrescriptionData.insert(END,Date_of_Registration.get()+"\t"+Ref.get()+"\t\t"+
            # PatientName.get()+"\t\t"+DateofBirth.get()+"\t\t"+NHSnumber.get()+"\t\t"+cmbTabletNames.get()+"\t"+
            # Number_of_Tablets.get()+"\t\t"+IssuedDate.get()+"\t\t"+ExpiryDate.get()+"\t\t"+DailyDose.get()+"\t\t"+
            # StorageAdvice.get()+"\t"+PatientId.get()+"\n")
            TextPrescriptionData.insert(END,"{:<12}{:<8}{:<14}{:<12}{:<10}{:<14}{:<12}{:<12}{:<12}{:<8}{:<16}{:<10}\n".format(Date_of_Registration.get(),Ref.get(),PatientName.get(),DateofBirth.get(),NHSnumber.get(),cmbTabletNames.get(),Number_of_Tablets.get(),IssuedDate.get(),ExpiryDate.get(),DailyDose.get(),StorageAdvice.get(),PatientId.get()))
            return

        def prescriptionfunc():
            Reference_num()
            TextPrescription.insert(END,"Patient Id: \t\t"+PatientId.get()+"\n")
            TextPrescription.insert(END,"Patient Name: \t\t"+PatientName.get()+"\n")
            TextPrescription.insert(END,"Tablet: \t\t"+cmbTabletNames.get()+"\n")
            TextPrescription.insert(END,"Number of Tablets: \t\t"+Number_of_Tablets.get()+"\n")
            TextPrescription.insert(END,"Daily Dose: \t\t"+DailyDose.get()+"\n")
            TextPrescription.insert(END,"Issued Date: \t\t"+IssuedDate.get()+"\n")
            TextPrescription.insert(END,"Expiry Date: \t\t"+ExpiryDate.get()+"\n")
            TextPrescription.insert(END,"Storage: \t\t"+StorageAdvice.get()+"\n")
            TextPrescription.insert(END,"More Information: \t\t"+MoreInfo.get()+"\n")
            return


        title=Label(self.root,text='Hospital Management System',font=("monotype corsiva",42,"bold"),bd=5,
                    relief=GROOVE,bg='#2eb8b8',fg='#000000')
        title.pack(side=TOP,fill=X)

        Manage_Frame=Frame(self.root,width=1510,height=400,bd=5,relief=RIDGE,bg='#0099cc')
        Manage_Frame.place(x=10,y=80)

        Button_Frame=Frame(self.root,width=1510,height=55,relief=RIDGE,bd=4,bg='#328695')
        Button_Frame.place(x=10,y=460)

        Data_Frame=LabelFrame(self.root,width=1510,height=270,relief=RIDGE,bd=4,bg='#266e73')
        Data_Frame.place(x=10,y=510)
 
        
        Data_FrameLeft=LabelFrame(Manage_Frame,width=1050,text='General Information',
                                  font=('arial',20,'italic bold'),height=390,bd=7,relief=RIDGE,bg='#0099cc')
        Data_FrameLeft.pack(side=LEFT)

        Data_FrameRight=LabelFrame(Manage_Frame,width=1050,text='Prescription',
                                  font=('arial',15,'italic bold'),height=390,bd=7,relief=RIDGE,bg='#0099cc')
        Data_FrameRight.pack(side=RIGHT)

        Data_Framedata=LabelFrame(Data_Frame,width=1050,text='Prescription Data',font=('arial',12,'italic bold'),
                                  height=390,bd=4,relief=RIDGE,bg='#3eb7bb')
        Data_Framedata.pack(side=LEFT)


        Datelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Date',padx=2,bg='#0099cc')
        Datelbl.grid(row=0,column=0,padx=10,pady=5,sticky=W)
        Datetxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Date_of_Registration)
        Datetxt.grid(row=0,column=1,padx=10,pady=5,sticky=W)

        Reflbl=Label(Data_FrameLeft,font=('arial',12,'bold'),state=DISABLED,width=20,text='Reference Id',padx=2,bg='#0099cc')
        Reflbl.grid(row=1,column=0,padx=10,pady=5,sticky=W)
        Reftxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Ref)
        Reftxt.grid(row=1,column=1,padx=10,pady=5,sticky=W)

        PatientIdlbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Patient Id',padx=2,bg='#0099cc')
        PatientIdlbl.grid(row=2,column=0,padx=10,pady=5,sticky=W)
        PatientIdtxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=PatientId)
        PatientIdtxt.grid(row=2,column=1,padx=10,pady=5,sticky=W)
 
        PatientNamelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Patient Name',padx=2,bg='#0099cc')
        PatientNamelbl.grid(row=3,column=0,padx=10,pady=5,sticky=W)
        PatientNametxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=PatientName)
        PatientNametxt.grid(row=3,column=1,padx=10,pady=5,sticky=W)
 
        DOBlbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Date of Birth',padx=2,bg='#0099cc')
        DOBlbl.grid(row=4,column=0,padx=10,pady=5,sticky=W)
        DOBtxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=DateofBirth)
        DOBtxt.grid(row=4,column=1,padx=10,pady=5,sticky=W)

        Addresslbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Address',padx=2,bg='#0099cc')
        Addresslbl.grid(row=5,column=0,padx=10,pady=5,sticky=W)
        Addresstxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=PatientAddress)
        Addresstxt.grid(row=5,column=1,padx=10,pady=5,sticky=W)

        NHSnumlbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='NHS number',padx=2,bg='#0099cc')
        NHSnumlbl.grid(row=6,column=0,padx=10,pady=5,sticky=W)
        NHSnumtxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=NHSnumber)
        NHSnumtxt.grid(row=6,column=1,padx=10,pady=5,sticky=W)

        Tabletlbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Tablet',padx=2,bg='#0099cc')
        Tabletlbl.grid(row=7,column=0,padx=10,pady=5,sticky=W)
        Tabletcmb=ttk.Combobox(Data_FrameLeft,textvariable=cmbTabletNames,width=25,state='readonly',
                               font=('arial',12,'bold'))
        Tabletcmb['values']=("","Paracetmol","dan-p","Dio-1","Calpol","Amlodinpine Besylate","Nexium",
                             "Meftal Spas","Dolo-650","plavix","Azithromycin")
        Tabletcmb.current(0)
        Tabletcmb.grid(row=7,column=1,padx=10,pady=5)

        No_of_tablbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Number of Tablets',padx=2,bg='#0099cc')
        No_of_tablbl.grid(row=8,column=0,padx=10,pady=5,sticky=W)
        No_of_tabtxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Number_of_Tablets)
        No_of_tabtxt.grid(row=8,column=1,padx=10,pady=5,sticky=W)

        HospitalCodelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Hospital Code',padx=2,bg='#0099cc')
        HospitalCodelbl.grid(row=0,column=2,padx=10,pady=5,sticky=W)
        HospitalCodetxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=HospitalCode)
        HospitalCodetxt.grid(row=0,column=3,padx=10,pady=5,sticky=W)

        StorageAdvicelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Storage Advice',padx=2,bg='#0099cc')
        StorageAdvicelbl.grid(row=1,column=2,padx=10,pady=5,sticky=W)
        StorageAdvicecmb=ttk.Combobox(Data_FrameLeft,textvariable=StorageAdvice,width=25,state='readonly',
                               font=('arial',12,'bold'))
        StorageAdvicecmb['values']=("","Under Room temp","below 5 degrees","Refrigration","below 0 degrees")
        StorageAdvicecmb.current(0)
        StorageAdvicecmb.grid(row=1,column=3,padx=10,pady=5,sticky=E)
        
        Lotlbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Lot Number',padx=2,bg='#0099cc')
        Lotlbl.grid(row=2,column=2,padx=10,pady=5,sticky=W)
        Lottxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Lot)
        Lottxt.grid(row=2,column=3,padx=10,pady=5,sticky=W)

        IssuedDatelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Issued Date',padx=2,bg='#0099cc')
        IssuedDatelbl.grid(row=3,column=2,padx=10,pady=5,sticky=W)
        IssuedDatetxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=IssuedDate)
        IssuedDatetxt.grid(row=3,column=3,padx=10,pady=5,sticky=W)

        ExpiryDatelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Expiry Date',padx=2,bg='#0099cc')
        ExpiryDatelbl.grid(row=4,column=2,padx=10,pady=5,sticky=W)
        ExpiryDatetxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=ExpiryDate)
        ExpiryDatetxt.grid(row=4,column=3,padx=10,pady=5,sticky=W)

        DailyDoselbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Daily Dosage',padx=2,bg='#0099cc')
        DailyDoselbl.grid(row=5,column=2,padx=10,pady=5,sticky=W)
        DailyDosetxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=DailyDose)
        DailyDosetxt.grid(row=5,column=3,padx=10,pady=5,sticky=W)

        SideEffectslbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Side Effects',padx=2,bg='#0099cc')
        SideEffectslbl.grid(row=6,column=2,padx=10,pady=5,sticky=W)
        SideEffectstxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=SideEffects)
        SideEffectstxt.grid(row=6,column=3,padx=10,pady=5,sticky=W)

        MoreInfolbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='More Information',padx=2,bg='#0099cc')
        MoreInfolbl.grid(row=7,column=2,padx=10,pady=5,sticky=W)
        MoreInfotxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=MoreInfo)
        MoreInfotxt.grid(row=7,column=3,padx=10,pady=5,sticky=W)

        Medicationlbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Medication',padx=2,bg='#0099cc')
        Medicationlbl.grid(row=8,column=2,padx=10,pady=5,sticky=W)
        Medicationtxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Medication)
        Medicationtxt.grid(row=8,column=3,padx=10,pady=5,sticky=W)

        
        TextPrescription=Text(Data_FrameRight,font=('arial',12,'bold'),width=55,height=17,padx=3,
                              pady=5)
        TextPrescription.grid(row=0,column=0)

        TextPrescriptionData=Text(Data_Framedata,font=('Courier New',10),width=205,height=12)
        TextPrescriptionData.grid(row=1,column=0)

        PrescriptionBtn=Button(Button_Frame,text='Prescription',bg='#ffaab0',activebackground='#fcceb2',
                               font=('arial',15,'bold'),width=20,command=prescriptionfunc)
        PrescriptionBtn.grid(row=0,column=0,padx=15)

        RecieptBtn=Button(Button_Frame,text='Prescription data',bg='#ffaab0',activebackground='#fcceb2',
                               font=('arial',15,'bold'),width=20,command=prescriptiondatafunc)
        RecieptBtn.grid(row=0,column=1,padx=15)

        ResetBtn=Button(Button_Frame,text='Reset',bg='#ffaab0',activebackground='#fcceb2',
                               font=('arial',15,'bold'),width=20,command=reset_btn)
        ResetBtn.grid(row=0,column=2,padx=15)

        DeleteBtn=Button(Button_Frame,text='Delete',bg='#ffaab0',activebackground='#fcceb2',
                               font=('arial',15,'bold'),width=20,command=delete_btn)
        DeleteBtn.grid(row=0,column=3,padx=15)

        ExitBtn=Button(Button_Frame,text='Exit',bg='#ffaab0',activebackground='#fcceb2',
                               font=('arial',15,'bold'),width=20,command=exit_btn)
        ExitBtn.grid(row=0,column=4,padx=15)

        # prescriptiondatarow=Label(Data_Framedata,bg='white',font=('Courier New',10),
        #                           text='Date\tReference Id\tPatient Name\tDate of Birth\tNHS number\tTablet\tNo of Tablets\tIssued Date\tExpiry Date\tDaily Dose\tStorage Advice\tPatient Id')
        prescriptiondatarow=Label(Data_Framedata,bg='white',font=('Courier New',10,'bold'),
        text='{:<12}{:<8}{:<14}{:<12}{:<10}{:<14}{:<12}{:<12}{:<12}{:<8}{:<16}{:<10}'.format(
        "Reg Date", "Ref Id", "Patient Name", "DOB", "NHS num", "Tablet", "No.Tablets", "Issued", "Expiry Date", "Dose", "Storage", "Patient Id" 
        ))
        prescriptiondatarow.grid(row=0,column=0,sticky=W)


class Doctor:
    def __init__(self,root):
        self.root=root
        self.root.title("Doctor Management System")
        self.root.geometry('1700x900+0+0')
        self.root.configure(background='black')
  
        Date_of_Registration=StringVar()
        Date_of_Registration.set(time.strftime("%d/%m/%y"))
        DrId=StringVar()
        Drname=StringVar()
        DOB=StringVar()
        Specs=StringVar()
        GovtPri=StringVar()
        Surgeries=StringVar()
        Experiences=StringVar()
        Nurses=StringVar()
        DrMobile=StringVar()
        PtName=StringVar()
        PatientAddress=StringVar()
        PtMobile=StringVar()
        Diseases=StringVar()
        Case=StringVar()
        BenefitCard=StringVar()
        Apptime=StringVar()
        PtAge=StringVar()

        def exit_btn():
             exit_btn=tkinter.messagebox.askyesno("Doctor Management System","Are you sure you want to exit?")
             if exit_btn>0:
                root.destroy()
                return
             
        def reset_btn():
            DrId.set("")
            Drname.set("")
            DOB.set("")
            Specs.set("")
            GovtPri.set("")
            Surgeries.set("")
            Experiences.set("")
            Nurses.set("")
            DrMobile.set("")
            PtName.set("")
            PatientAddress.set("")
            PtMobile.set("")
            Diseases.set("")
            Case.set("")
            BenefitCard.set("")
            Apptime.set("")
            PtAge.set("")
            return
        
        def delete_btn():
            DrId.set("")
            Drname.set("")
            DOB.set("")
            Specs.set("")
            GovtPri.set("")
            Surgeries.set("")
            Experiences.set("")
            Nurses.set("")
            DrMobile.set("")
            PtName.set("")
            PatientAddress.set("")
            PtMobile.set("")
            Diseases.set("")
            Case.set("")
            BenefitCard.set("")
            Apptime.set("")
            PtAge.set("")
            TextPrescription.delete("1.0",END)
            TextPrescriptionData.delete("1.0",END)
            return

        def patient_id():
            ranNum=random.randint(10000,99999)
            randomNumber=str(ranNum)
            DrId.set(randomNumber)

        def prescriptiondatafunc():
            patient_id()
            TextPrescriptionData.insert(END,
            '{:<12}{:<12}{:<12}{:<18}{:<10}{:<12}{:<12}{:<10}{:<14}{:<12}{:<14}{:<6}\n'.format(
             Date_of_Registration.get(),DrId.get(),DOB.get(),Specs.get(),GovtPri.get(),Surgeries.get(),Experiences.get(),Nurses.get(),DrMobile.get(),PtName.get(),Case.get(),PtAge.get()))

        def prescriptionfunc():
            patient_id()
            TextPrescription.delete("1.0", END)
            TextPrescription.insert(END, "DOCTOR PRESCRIPTION\n")
            TextPrescription.insert(END, "-"*40 + "\n")
            TextPrescription.insert(END, f"Doctor Name : {Drname.get()}\n")
            TextPrescription.insert(END, f"Specialization : {Specs.get()}\n")
            TextPrescription.insert(END, f"Patient Name : {PtName.get()}\n")
            TextPrescription.insert(END, f"Patient Age : {PtAge.get()}\n")
            TextPrescription.insert(END, f"Disease : {Diseases.get()}\n")
            TextPrescription.insert(END, f"Case Type : {Case.get()}\n")
            TextPrescription.insert(END, f"Appointment Time : {Apptime.get()}\n")
                
        

        title=Label(self.root,text="Doctor Management System",font=('monotype corsiva',42,'bold'),bd=5,
        relief=GROOVE,bg='#b7d8d6',fg='black')
        title.pack(side=TOP,fill=X)
        
        Manage_Frame=Frame(self.root,width=1510,height=400,bd=5,relief=RIDGE,bg='#789e9e')
        Manage_Frame.place(x=10,y=80)

        Buttons_Frame=Frame(self.root,width=1510,height=55,bd=5,relief=RIDGE,bg='#eef3db')
        Buttons_Frame.place(x=10,y=460)

        Data_Frame=Frame(self.root,width=1510,height=270,bd=5,relief=RIDGE,bg='#eef3db')
        Data_Frame.place(x=10,y=510)

        Data_FrameLeft=LabelFrame(Manage_Frame,width=1050,text='General Information',
                                  font=('arial',20,'italic bold'),height=390,bd=7,pady=1,relief=RIDGE,bg='#789e9e')
        Data_FrameLeft.pack(side=LEFT)

        Data_Framedata=LabelFrame(Data_Frame,width=1050,text='Doctor Details',
                                  font=('arial',12,'italic bold'),height=390,bd=7,relief=RIDGE,bg='#b7d8d6')
        Data_Framedata.pack(side=LEFT)

        Data_FrameRight=LabelFrame(Manage_Frame,width=1050,text='Patients Information',
                                  font=('arial',15,'italic bold'),height=390,bd=7,relief=RIDGE,bg='#789e9e')
        Data_FrameRight.pack(side=RIGHT)
        
        DrIdlbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Doctor Id',bg='#789e9e')
        DrIdlbl.grid(row=0,column=0,padx=10,pady=5,sticky=W)
        DrIdtxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,state=DISABLED,textvariable=DrId)
        DrIdtxt.grid(row=0,column=1,padx=10,pady=5,sticky=E)

        DrNamelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Doctor Name',bg='#789e9e')
        DrNamelbl.grid(row=1,column=0,padx=10,pady=5,sticky=W)
        DrNametxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Drname)
        DrNametxt.grid(row=1,column=1,padx=10,pady=5,sticky=E)

        DOBlbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Date of Birth',bg='#789e9e')
        DOBlbl.grid(row=2,column=0,padx=10,pady=5,sticky=W)
        DOBtxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=DOB)
        DOBtxt.grid(row=2,column=1,padx=10,pady=5,sticky=E)

        specslbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Specialization',bg='#789e9e')
        specslbl.grid(row=3,column=0,padx=10,pady=5,sticky=W)
        specstxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Specs)
        specstxt.grid(row=3,column=1,padx=10,pady=5,sticky=E)

        GovtPrilbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Govt/Pri',bg='#789e9e')
        GovtPrilbl.grid(row=4,column=0,padx=10,pady=5,sticky=W)
        GovtPricmb=ttk.Combobox(Data_FrameLeft,textvariable=GovtPri,width=25,state='readonly',
                                font=('arial',12,'bold'))
        GovtPricmb['values']=("","Government","Private")
        GovtPricmb.current(0)
        GovtPricmb.grid(row=4,column=1,padx=10,pady=5,sticky=E)

        Surgerylbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Surgeries',bg='#789e9e')
        Surgerylbl.grid(row=5,column=0,padx=10,pady=5,sticky=W)
        Surgerytxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Surgeries)
        Surgerytxt.grid(row=5,column=1,padx=10,pady=5,sticky=E)

        Experienceslbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Experience',bg='#789e9e')
        Experienceslbl.grid(row=6,column=0,padx=10,pady=5,sticky=W)
        Experiencestxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Experiences)
        Experiencestxt.grid(row=6,column=1,padx=10,pady=5,sticky=E)

        Nurseslbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Nurses',bg='#789e9e')
        Nurseslbl.grid(row=7,column=0,padx=10,pady=5,sticky=W)
        Nursestxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Nurses)
        Nursestxt.grid(row=7,column=1,padx=10,pady=5,sticky=E)

        DrMobilelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Doctor Mobile No',bg='#789e9e')
        DrMobilelbl.grid(row=8,column=0,padx=10,pady=5,sticky=W)
        DrMobiletxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=DrMobile)
        DrMobiletxt.grid(row=8,column=1,padx=10,pady=5,sticky=E)

        Datelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Date',padx=2,bg='#789e9e')
        Datelbl.grid(row=0,column=2,padx=10,pady=5,sticky=W)
        Datetxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Date_of_Registration)
        Datetxt.grid(row=0,column=3,padx=10,pady=5,sticky=E)

        PtNamelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Patient name',bg='#789e9e')
        PtNamelbl.grid(row=1,column=2,padx=10,pady=5,sticky=W)
        PtNametxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=PtName)
        PtNametxt.grid(row=1,column=3,padx=10,pady=5,sticky=E)

        Apptimelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Appointment Time',bg='#789e9e')
        Apptimelbl.grid(row=2,column=2,padx=10,pady=5,sticky=W)
        Apptimetxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Apptime)
        Apptimetxt.grid(row=2,column=3,padx=10,pady=5,sticky=E) 

        PtAgelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Patient Age',bg='#789e9e')
        PtAgelbl.grid(row=3,column=2,padx=10,pady=5,sticky=W)
        PtAgetxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=PtAge)
        PtAgetxt.grid(row=3,column=3,padx=10,pady=5,sticky=E)

        PatientAddresslbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Patient Address',bg='#789e9e')
        PatientAddresslbl.grid(row=4,column=2,padx=10,pady=5,sticky=W)
        PatientAddresstxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=PatientAddress)
        PatientAddresstxt.grid(row=4,column=3,padx=10,pady=5,sticky=E)

        PtMobilelbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Patient Mobile',bg='#789e9e')
        PtMobilelbl.grid(row=5,column=2,padx=10,pady=5,sticky=W)
        PtMobiletxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=PtMobile)
        PtMobiletxt.grid(row=5,column=3,padx=10,pady=5,sticky=E)
        
        Diseaseslbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Diseases',bg='#789e9e')
        Diseaseslbl.grid(row=6,column=2,padx=10,pady=5,sticky=W)
        Diseasestxt=Entry(Data_FrameLeft,font=('arial',12,'bold'),width=27,textvariable=Diseases)
        Diseasestxt.grid(row=6,column=3,padx=10,pady=5,sticky=E)

        Caselbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Case',bg='#789e9e')
        Caselbl.grid(row=7,column=2,padx=10,pady=5,sticky=W)
        Casecmb=ttk.Combobox(Data_FrameLeft,textvariable=Case,width=25,state='readonly',
                             font=('arial',12,'bold'))
        Casecmb['values']=("","New Case","Old Case")
        Casecmb.current(0)
        Casecmb.grid(row=7,column=3,padx=10,pady=5,sticky=E)

        BenefitCardlbl=Label(Data_FrameLeft,font=('arial',12,'bold'),width=20,text='Benifit Card',bg='#789e9e')
        BenefitCardlbl.grid(row=8,column=2,padx=10,pady=5,sticky=W)
        BenefitCardcmb=ttk.Combobox(Data_FrameLeft,textvariable=BenefitCard,width=25,state='readonly',
                             font=('arial',12,'bold'))
        BenefitCardcmb['values']=("","Ayushman card","Insurance","senior citizen","Army card")
        BenefitCardcmb.current(0)
        BenefitCardcmb.grid(row=8,column=3,padx=10,pady=5,sticky=E)

        TextPrescription=Text(Data_FrameRight,font=('arial',12,'bold'),width=55,height=17,padx=3,
                              pady=5)
        TextPrescription.grid(row=0,column=0)
        TextPrescriptionData=Text(Data_Framedata,font=('Courier New',10,'bold'),width=205,height=12)
        TextPrescriptionData.grid(row=1,column=0)

        PrescriptionBtn=Button(Buttons_Frame,text='Patient Information',bg='#fa615a',activebackground='#cc6686',
                               font=('arial',15,'bold'),width=22,command=prescriptionfunc)
        PrescriptionBtn.grid(row=0,column=0,padx=13)

        DocDetailsBtn=Button(Buttons_Frame,text='Doctor Details',bg='#fa615a',activebackground='#cc6686',
                               font=('arial',15,'bold'),width=22,command=prescriptiondatafunc)
        DocDetailsBtn.grid(row=0,column=1,padx=13)

        ResetBtn=Button(Buttons_Frame,text='Reset',bg='#fa615a',activebackground='#cc6686',
                               font=('arial',15,'bold'),width=20,command=reset_btn)
        ResetBtn.grid(row=0,column=2,padx=13)

        DeleteBtn=Button(Buttons_Frame,text='Delete',bg='#fa615a',activebackground='#cc6686',
                               font=('arial',15,'bold'),width=20,command=delete_btn)
        DeleteBtn.grid(row=0,column=3,padx=13)

        ExitBtn=Button(Buttons_Frame,text='Exit',bg='#fa615a',activebackground='#cc6686',
                               font=('arial',15,'bold'),width=20,command=exit_btn)
        ExitBtn.grid(row=0,column=4,padx=13)

        
        prescriptiondatarow=Label(Data_Framedata,bg='white',font=('Courier New',10,'bold'),
                                  text='{:<12}{:<12}{:<12}{:<18}{:<10}{:<12}{:<12}{:<10}{:<14}{:<12}{:<14}{:<6}'.format(
                                      "Date","Doctor Id","DOB","Specialization","Gov/Pri","Surgeries","Experience","Nurses","Doc Mobile","PtName","Case","PtAge"
                                  ))
        prescriptiondatarow.grid(row=0,column=0,sticky=W)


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

        def Add_btn():
            generate_id()
            TextPrescriptionData.insert(END,
            "{:<12}{:<10}{:<20}{:<18}{:<10}{:<10}{:<10}{:<15}\n".format(
                MedId.get(),MedName.get(),Company.get(),Quantity.get(),Price.get(),MfgDate.get(),ExpDate.get(),Batchno.get()))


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


# class windows2:
#     def __init__(self,master):
#         self.master=master
#         self.master.title("Patient Management System")
#         self.master.geometry('1350x750+0+0')
#         self.frame=Frame(self.master)
#         self.frame.pack()


# class windows3:
#     def __init__(self,master):
#         self.master=master
#         self.master.title("Hospital Management System")
#         self.master.geometry('1350x750+0+0')
#         self.frame=Frame(self.master)
#         self.frame.pack()


# class windows4:
#     def __init__(self,master):
#         self.master=master
#         self.master.title("Doctor Management System")
#         self.master.geometry('1350x750+0+0')
#         self.frame=Frame(self.master)
#         self.frame.pack()


# class windows5:
#     def __init__(self,master):
#         self.master=master
#         self.master.title("Medicine Management System")
#         self.master.geometry('1350x750+0+0')
#         self.frame=Frame(self.master)
#         self.frame.pack()


if __name__=="__main__":
    main()

    