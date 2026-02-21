import random
import time
import datetime
from tkinter import *
from tkinter import ttk
import tkinter.messagebox

class Registration:
    def __init__(self,root):
        self.root=root
        self.root.title("Patient Registration System")
        self.root.geometry("1350x750+0+0")
        self.root.configure(background="black")


        Date_of_Registration=StringVar()
        Date_of_Registration.set(time.strftime("%d/%m/%y"))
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
        
        def Reference_number():
            ran_num=random.randint(10000,999999)
            randomNumber=str(ran_num)
            Ref.set(randomNumber)

        def membership_fees():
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
if __name__=="__main__":
    root=Tk()
    app=Registration(root)
    root.mainloop()