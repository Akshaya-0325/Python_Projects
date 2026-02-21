import random
import time
import datetime
from tkinter import *
from tkinter import ttk
import tkinter.messagebox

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




if __name__=='__main__':
    root=Tk()
    app=Doctor(root)
    root.mainloop()