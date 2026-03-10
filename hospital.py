from tkinter import*
import pyqrcode
from PIL import Image,ImageTk

from tkinter import  messagebox
import mysql.connector
from tkinter.ttk import Combobox
from tkcalendar import DateEntry
from gtts import gTTS
import pyttsx3
voice =pyttsx3.init()
def voice_p():
    voice.say('please scan the qr code and complete payment.Thank you')
    voice.setProperty('volume',1.0)
    voice.setProperty('rate',250)
    voice.runAndWait()
#MAX_APPOINTMENTS = 10
conn = mysql.connector.connect(host='localhost',user='root',password='dhana@123',database='hospital')
cursor= conn.cursor()
cursor.execute("""select DoctorID,Name from doctors""")
doctor_data = cursor.fetchall()
doctor_list=["Select Doctor"]
doctor_dict={}
for row in doctor_data:
    doctor_list.append(row[1])
    doctor_dict[row[1]] = row[0]

x=Tk()
x.title('Hospital Kiosk')
x.geometry('2500x1600')
x.configure(bg='light blue')
img = Image.open(r"C:\Users\Admin\Desktop\HOSP.PNG")
img =img.resize((500,600))
bg = ImageTk.PhotoImage(img)
bg_lbl= Label(x,image=bg,bd=0)
bg_lbl.place(x=30,y=50)
Label(x,text="Welcome to Hospital Kiosk",font=('arial',30,'bold'),bg='white').place(x=250,y=10)
frame = Frame(x,bg='white').place(x=520,y=120,width=420,height=420)
title = Label(frame,text='Patient Details',font=('arial',24,'bold'),bg='white',fg='blue')
title.place(x=650,y=80)
lbl_name = Label(frame,text='Patient Name:',font=('arial',16,'bold'),bg='white')
lbl_name.place(x=650,y=140)
ent_name =Entry(frame,font=('arial',16,'bold'))
ent_name.place(x=820,y=140)
lbl_age = Label(frame,text="Age:",font=('arial',16,'bold'),bg='white')
lbl_age.place(x=650,y=180)
age_ent = Entry(frame,font=('arial',16,'bold'),bg='white')
age_ent.place(x=820,y=180)
lbl_gender = Label(frame,text="Gender:",font=('arial',16,'bold'),bg='white')
lbl_gender.place(x=650,y=220)
gen_ent = Entry(frame,font=('arial',16,'bold'),bg='white')
gen_ent.place(x=820,y=220)
lbl_phon = Label(frame,text='Phone No:',font=('arial',16,'bold'),bg='white')
lbl_phon.place(x=650,y=260)
ph_ent = Entry(frame,font=("arial",16,'bold'),bg='white')
ph_ent.place(x=820,y=260)
lbl_doc = Label(frame,text="Doctor",font=('arial',16,'bold'),bg='white')
lbl_doc.place(x=650,y=300)
dc_comb=Combobox(frame,values=doctor_list,font=('arial',16,'bold'),width=30)
dc_comb.place(x=820,y=300)
dc_comb.set("Select Doctor")
lbl_app = Label(frame,text='AppointmentDate',font=('arial',16,'bold'),bg='white')
lbl_app.place(x=650,y=340)
app_ent = DateEntry(frame,width=30,date_pattern='yyyy-mm-dd')
app_ent.place(x=820,y=340)
lbl_time = Label(frame,text='AppointmentTime',font=('arial',16,'bold'),bg='white')
lbl_time.place(x=650,y=380)
ti_ent = Entry(frame)
ti_ent.place(x=820,y=380)
qr_lbl = Label(frame)
qr_lbl.place(x=850,y=520)


def submit():
    name = ent_name.get().strip()
    age = age_ent.get().strip()
    gen =gen_ent.get().strip()
    ph = ph_ent.get().strip()
    doc_name = dc_comb.get().strip()

    app_date = app_ent.get().strip()
    app_time = ti_ent.get().strip()

    while app_time and not app_time[0].isdigit():
        app_time = app_time[1:]
        parts = app_time.split(":")
        if len(parts)==2:
            app_time+=":00"
        else:
            messagebox.showerror('error','invalid time')
            exit()

    print('Patient name:',name)
    print("Age:",age)
    print('Gender:',gen)
    print('Phone_no:',ph)
    print("data from gui:",name,age,gen,ph)
    cursor.execute('select DoctorID from doctors where Name=%s',(doc_name,))
    result = cursor.fetchone()
    if result is None:
        messagebox.showerror("Error",'Doctor not found')
        return
    MAX_APPOINTMENTS = 10
    doc_id = result[0]
    cursor.execute("select PatientID from Patients where Name = %s and Age = %s and Contact = %s",(name,age,ph))
    patient = cursor.fetchone()
    if patient:
        patient_id = patient[0]
    else:
        cursor.execute('insert into Patients(Name,Age,Contact)values(%s,%s,%s)',(name,age,ph))
        conn.commit()
        patient_id = cursor.lastrowid





    if  doc_name == 'select Doctor':
        messagebox.showerror('Error:',"Invalid Information")
        return
    if not name or not age or not ph or not doc_name or not app_date:
        messagebox.showwarning("Miising Data",'Please fill all fields')
        return
    cursor.execute('select count(*) from appointments where DoctorID = %s and AppointmentDate = %s and AppointmentTime = %s',(doc_id,app_date,app_time))

    appoint_count = cursor.fetchone()[0]

    vtoken = appoint_count + 1
    amount = 500

    cursor.execute(
        'insert into appointments(PatientID,DoctorID,AppointmentDate,AppointmentTime,vtoken,payment)''values(%s,%s,%s,%s,%s,%s)',
        (patient_id, doc_id, app_date, app_time, vtoken,amount))
    '''if current_count>=MAX_APPOINTMENTS:
        messagebox.showerror("Fully booked","Ddctor unavailable on this date:")
        return'''
    #vtoken = current_count + 1
    print(patient_id)
    print(appoint_count)
    print(vtoken)
    print(amount)
    if appoint_count>=MAX_APPOINTMENTS:
        messagebox.showerror("Fully booked","Ddctor unavailable on this date:")
        return

    conn.commit()
    messagebox.showinfo("Doctor available",f"Doctor is available on {app_date}.\n your vtoken is {vtoken}")

    print('inserted successfully')
    qr_data = f"Patient: {name}\nDoctor : {doc_name}\nToken : {vtoken}\nAmount : {amount}"
    qr =  pyqrcode.create(qr_data)
    qr.png('payment_qr.png',scale=6)
    img = Image.open('payment_qr.png')
    img = img.resize((200,200))
    qr_img = ImageTk.PhotoImage(img)
    qr_lbl.config(image = qr_img)
    qr_lbl.image = qr_img
    voice_p()


    messagebox.showinfo("Success:", f"Appointment booked for {name}")
    conn.commit()








btn_sub = Button(frame,text='Submit',font=('arial',20,'bold'),bg='red',fg='white',width=12,command=submit)
btn_sub.place(x=800,y=420)
def clear():
    ent_name.delete(0,END)
    age_ent.delete(0,END)
    gen_ent.delete(0,END)
    ph_ent.delete(0,END)
    app_ent.delete(0,END)
    ti_ent.delete(0,END)
    dc_comb.delete(0,END)
btn_clr = Button(frame,text='Clear',font=('arial',20,'bold'),bg='red',fg='white',width=12,command=clear)
btn_clr.place(x=800,y=480)





x.mainloop()