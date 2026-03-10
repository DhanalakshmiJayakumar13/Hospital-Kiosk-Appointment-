create database hospital
use hospital
create table patients(PatientID int primary key,Name varchar(50),Age int,Contact varchar(15))
create table doctors(DoctorID int primary key,Name varchar(50),Department varchar(50),AvailableTimes varchar(50))
create table appointments(AppointmentID int primary key,PatientID int,DoctorID int,AppointmentDate date,AppointmentTime varchar(10),foreign key(PatientID) references patients(PatientID),foreign key(DoctorID) references doctors(DoctorID))
insert into patients values(5,'Jaffar',68,'9940572596')
insert into doctors values(103,'Dr.Chokkalingam','Cardiology','06:00-09:00')
insert into appointments values(1005,5,101,'2026-02-21','12:00')
select*from appointments
select DoctorID,Name,Department,AvailableTimes from doctors
select* from appointments join patients on appointments.PatientID = patients.PatientID join doctors on appointments.DoctorID = doctors.DoctorID
select*from appointments where DoctorID=101 and AppointmentDate = '2026-02-20' and AppointmentTime = '10:00'
select AppointmentTime from appointments where DoctorID = 101 and AppointmentDate='2026-02-20'
select patients.Name as Patient_Name,doctors.Name as Doctor_Name,appointments.AppointmentDate from appointments join patients on appointments.PatientID = patients.PatientID join doctors on appointments.DoctorID = doctors.DoctorID
select PatientID,Name from patients order by PatientID desc limit 1
select* from appointments