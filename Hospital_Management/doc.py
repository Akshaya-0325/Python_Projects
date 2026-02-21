import random
import time
import datetime
from tkinter import *
from tkinter import ttk
import tkinter.messagebox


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

if __name__=='__main__':
    root=Tk()
    app=Hospital(root)
    root.mainloop()
