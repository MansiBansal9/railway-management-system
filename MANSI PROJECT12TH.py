import mysql.connector as a

con=a.connect(host='localhost',user='root',passwd='tiger')
c=con.cursor()
c.execute('use railway_system')

def addtrain():
    n=input("Enter train Name: ")   
    d=input("Enter destination of train : ")
    no=int(input("Enter train number: "))
    s=int(input("enter Total seats: "))
    t=input("Enter time: ")
    data=(n,d,no,s,t)
    sql='insert into trains values(%s, %s, %s, %s, %s);'
    c=con.cursor()
    c.execute(sql, data)
    con.commit()
    print("\ntrain Added Successfully...\n")
    wait = input('\nPress "ENTER" for APPLICATION.....\n')
    

def to_reserve():
    p=input("Enter passenger Name: ")
    n=input("Enter train name.: ")
    no=int(input("Enter train number: "))
    d=input("Enter Date: ")
    a="insert into passengers values(%s, %s, %s, %s);"
    data=(p,n,no,d)
    c=con.cursor()
    c.execute(a,data)
    con.commit()
    print("\n*****reservation done succesfully in train ",n,"for",p,"*****")
    wait = input('\nPress "ENTER" for APPLICATION.....\n')
    
    

def cancel():
    p=input("Enter passenger Name: ")
    n=input("Enter train name: ")
    no=int(input("Enter train number: "))
    d=input("Enter Date: ")
    c=con.cursor()
    c.execute("delete from passengers where pname='{}'".format(p))
    con.commit()
    print("*****booking of seats cancelled for: ",p ,"in",n,"******")
    wait = input('\nPress "ENTER" for APPLICATION.....\n')
    
    
    

def delete_train():
    no=int(input("Enter train number:"))
    c=con.cursor()
    c.execute("delete from trains where tno='{}'".format(no))
    con.commit()
    print("train deleted successfully...\n")
    print('ENTER 2 IN APPLICATION TO DISPLAY.')
    wait = input('\nPress "ENTER" for APPLICATION.....\n')
    

def display():
    c=con.cursor()
    c.execute('select * from trains')
    m=c.fetchall()
    if len(m)==0:
        print('THERE IS NO RECORD OF ANY TRAIN...')
    for i in m:
        print("TRAIN NAME: ",i[0])
        print("DESTINATION: ",i[1])
        print("TRAIN NUMBER: ",i[2])
        print("TOTAL SEATS AVAILABLE:",i[3])
        print("TIME:",i[4])
        print('\n')
   
    wait = input('\nPress "ENTER" for APPLICATION...\n')
    
    
def update():
    n=input('Enter name of the Train which is to be updated: ')
    s=input('Enter updated timing of the train: ')
    b=int(input('Enter number of the train in which changes are made: '))
    c=con.cursor()
    c.execute('update trains set time="{}" where tno={}'.format(s,b))
    con.commit()
    print('TIMINGS ARE UPDATED SUCCESSFULLY...\n')
    print('ENTER 2 IN APPLICATION TO DISPLAY.')
    wait=input('Press "ENTER" for APPLICATION...\n')
    

def main():
    while True:
        print(""" RAILWAY RESERVATION SYSTEM 
        ______________________________ 
        1. TO ADD TRAIN 
        2. TO DISPLAY TRAINS 
        3. TO RESERVE SEAT 
        4. TO CANCEL THE RESERVED SEAT 
        5. TO DELETE A TRAIN 
        6. TO UPDATE TIME OF A TRAIN  
        7. TO EXIT THE PROGRAM """)
        print('\n')
        choice = input("Enter Task No:")
        print('\n')
        if choice == '1':
            addtrain()
        elif choice == '2':
            display()
        elif choice == '3':
            to_reserve()
        elif choice == '4':
            cancel()
        elif choice == '5':
            delete_train()
        elif choice == '6':
            update()
        elif choice == '7':
            print('Thank you. and have a great day ahead.. ..\n')
            break

main()
           
'''output
 RAILWAY RESERVATION SYSTEM 
        ______________________________ 
        1. TO ADD TRAIN 
        2. TO DISPLAY TRAINS 
        3. TO RESERVE SEAT 
        4. TO CANCEL THE RESERVED SEAT 
        5. TO DELETE A TRAIN 
        6. TO UPDATE TIME OF A TRAIN  
        7. TO EXIT THE PROGRAM 


Enter Task No:2


TRAIN NAME:  deccan odyssey
DESTINATION:  mumbai to ratnagiri
TRAIN NUMBER:  10101
TOTAL SEATS AVAILABLE: 1300
TIME: 6pm


TRAIN NAME:  SHATABDI EXPRESS
DESTINATION:  DELHI TO CHANDIGARH
TRAIN NUMBER:  12045
TOTAL SEATS AVAILABLE: 1500
TIME: 5PM


TRAIN NAME:  DECCAN QUEEN EXPRESS
DESTINATION:  MUMBAI TO PUNE
TRAIN NUMBER:  12123
TOTAL SEATS AVAILABLE: 1232
TIME: 4AM


TRAIN NAME:  DURONTO EXPRESS
DESTINATION:  DELHI TO HOWRAH
TRAIN NUMBER:  12273
TOTAL SEATS AVAILABLE: 1000
TIME: 3AM


TRAIN NAME:  TAJ EXPRESS
DESTINATION:  DELHI TO AGRA
TRAIN NUMBER:  12279
TOTAL SEATS AVAILABLE: 1200
TIME: 2PM


TRAIN NAME:  palace on wheels
DESTINATION:  delhi to agra
TRAIN NUMBER:  12301
TOTAL SEATS AVAILABLE: 1200
TIME: 3pm


TRAIN NAME:  MAHARAJAS EXPRESS
DESTINATION:  DELHI TO MUMBAI
TRAIN NUMBER:  16191
TOTAL SEATS AVAILABLE: 1200
TIME: 6PM


TRAIN NAME:  HIMSAGAR EXPRESS
DESTINATION:  KANYAKUMARI TO JAMMU
TRAIN NUMBER:  16317
TOTAL SEATS AVAILABLE: 1200
TIME: 5PM


TRAIN NAME:  vande bharat express
DESTINATION:  delhi to varanasi
TRAIN NUMBER:  22435
TOTAL SEATS AVAILABLE: 1200
TIME: 12am


TRAIN NAME:  SHRI SHAKTI EXPRESS
DESTINATION:  DELHI TO KATRA 
TRAIN NUMBER:  22461
TOTAL SEATS AVAILABLE: 1000
TIME: 3pm



Press "ENTER" for APPLICATION...

 RAILWAY RESERVATION SYSTEM 
        ______________________________ 
        1. TO ADD TRAIN 
        2. TO DISPLAY TRAINS 
        3. TO RESERVE SEAT 
        4. TO CANCEL THE RESERVED SEAT 
        5. TO DELETE A TRAIN 
        6. TO UPDATE TIME OF A TRAIN  
        7. TO EXIT THE PROGRAM 


Enter Task No:3


Enter passenger Name: shiv kumari
Enter train name.: vande bharat express
Enter train number: 22435
Enter Date: 2019-09-08

*****reservation done succesfully in train  vande bharat express for shiv kumari *****

Press "ENTER" for APPLICATION.....

 RAILWAY RESERVATION SYSTEM 
        ______________________________ 
        1. TO ADD TRAIN 
        2. TO DISPLAY TRAINS 
        3. TO RESERVE SEAT 
        4. TO CANCEL THE RESERVED SEAT 
        5. TO DELETE A TRAIN 
        6. TO UPDATE TIME OF A TRAIN  
        7. TO EXIT THE PROGRAM 


Enter Task No:4


Enter passenger Name: dev
Enter train name: palace on wheels
Enter train number: 12301
Enter Date: 2019-09-09
*****booking of seats cancelled for:  dev in palace on wheels ******

Press "ENTER" for APPLICATION.....

 RAILWAY RESERVATION SYSTEM 
        ______________________________ 
        1. TO ADD TRAIN 
        2. TO DISPLAY TRAINS 
        3. TO RESERVE SEAT 
        4. TO CANCEL THE RESERVED SEAT 
        5. TO DELETE A TRAIN 
        6. TO UPDATE TIME OF A TRAIN  
        7. TO EXIT THE PROGRAM 


Enter Task No:2


TRAIN NAME:  deccan odyssey
DESTINATION:  mumbai to ratnagiri
TRAIN NUMBER:  10101
TOTAL SEATS AVAILABLE: 1300
TIME: 6pm


TRAIN NAME:  SHATABDI EXPRESS
DESTINATION:  DELHI TO CHANDIGARH
TRAIN NUMBER:  12045
TOTAL SEATS AVAILABLE: 1500
TIME: 5PM


TRAIN NAME:  DECCAN QUEEN EXPRESS
DESTINATION:  MUMBAI TO PUNE
TRAIN NUMBER:  12123
TOTAL SEATS AVAILABLE: 1232
TIME: 4AM


TRAIN NAME:  DURONTO EXPRESS
DESTINATION:  DELHI TO HOWRAH
TRAIN NUMBER:  12273
TOTAL SEATS AVAILABLE: 1000
TIME: 3AM


TRAIN NAME:  TAJ EXPRESS
DESTINATION:  DELHI TO AGRA
TRAIN NUMBER:  12279
TOTAL SEATS AVAILABLE: 1200
TIME: 2PM


TRAIN NAME:  palace on wheels
DESTINATION:  delhi to agra
TRAIN NUMBER:  12301
TOTAL SEATS AVAILABLE: 1200
TIME: 3pm


TRAIN NAME:  MAHARAJAS EXPRESS
DESTINATION:  DELHI TO MUMBAI
TRAIN NUMBER:  16191
TOTAL SEATS AVAILABLE: 1200
TIME: 6PM


TRAIN NAME:  HIMSAGAR EXPRESS
DESTINATION:  KANYAKUMARI TO JAMMU
TRAIN NUMBER:  16317
TOTAL SEATS AVAILABLE: 1200
TIME: 5PM


TRAIN NAME:  vande bharat express
DESTINATION:  delhi to varanasi
TRAIN NUMBER:  22435
TOTAL SEATS AVAILABLE: 1200
TIME: 12am


TRAIN NAME:  SHRI SHAKTI EXPRESS
DESTINATION:  DELHI TO KATRA 
TRAIN NUMBER:  22461
TOTAL SEATS AVAILABLE: 1000
TIME: 3pm



Press "ENTER" for APPLICATION...

 RAILWAY RESERVATION SYSTEM 
        ______________________________ 
        1. TO ADD TRAIN 
        2. TO DISPLAY TRAINS 
        3. TO RESERVE SEAT 
        4. TO CANCEL THE RESERVED SEAT 
        5. TO DELETE A TRAIN 
        6. TO UPDATE TIME OF A TRAIN  
        7. TO EXIT THE PROGRAM 


Enter Task No:5


Enter train number:16317
train deleted successfully...

ENTER 2 IN APPLICATION TO DISPLAY.

Press "ENTER" for APPLICATION.....

 RAILWAY RESERVATION SYSTEM 
        ______________________________ 
        1. TO ADD TRAIN 
        2. TO DISPLAY TRAINS 
        3. TO RESERVE SEAT 
        4. TO CANCEL THE RESERVED SEAT 
        5. TO DELETE A TRAIN 
        6. TO UPDATE TIME OF A TRAIN  
        7. TO EXIT THE PROGRAM 


Enter Task No:6


Enter name of the Train which is to be updated:  SHRI SHAKTI EXPRESS
Enter updated timing of the train: 9pm
Enter number of the train in which changes are made: 22461
TIMINGS ARE UPDATED SUCCESSFULLY...

ENTER 2 IN APPLICATION TO DISPLAY.
Press "ENTER" for APPLICATION...

 RAILWAY RESERVATION SYSTEM 
        ______________________________ 
        1. TO ADD TRAIN 
        2. TO DISPLAY TRAINS 
        3. TO RESERVE SEAT 
        4. TO CANCEL THE RESERVED SEAT 
        5. TO DELETE A TRAIN 
        6. TO UPDATE TIME OF A TRAIN  
        7. TO EXIT THE PROGRAM 


Enter Task No:2


TRAIN NAME:  deccan odyssey
DESTINATION:  mumbai to ratnagiri
TRAIN NUMBER:  10101
TOTAL SEATS AVAILABLE: 1300
TIME: 6pm


TRAIN NAME:  SHATABDI EXPRESS
DESTINATION:  DELHI TO CHANDIGARH
TRAIN NUMBER:  12045
TOTAL SEATS AVAILABLE: 1500
TIME: 5PM


TRAIN NAME:  DECCAN QUEEN EXPRESS
DESTINATION:  MUMBAI TO PUNE
TRAIN NUMBER:  12123
TOTAL SEATS AVAILABLE: 1232
TIME: 4AM


TRAIN NAME:  DURONTO EXPRESS
DESTINATION:  DELHI TO HOWRAH
TRAIN NUMBER:  12273
TOTAL SEATS AVAILABLE: 1000
TIME: 3AM


TRAIN NAME:  TAJ EXPRESS
DESTINATION:  DELHI TO AGRA
TRAIN NUMBER:  12279
TOTAL SEATS AVAILABLE: 1200
TIME: 2PM


TRAIN NAME:  palace on wheels
DESTINATION:  delhi to agra
TRAIN NUMBER:  12301
TOTAL SEATS AVAILABLE: 1200
TIME: 3pm


TRAIN NAME:  MAHARAJAS EXPRESS
DESTINATION:  DELHI TO MUMBAI
TRAIN NUMBER:  16191
TOTAL SEATS AVAILABLE: 1200
TIME: 6PM


TRAIN NAME:  vande bharat express
DESTINATION:  delhi to varanasi
TRAIN NUMBER:  22435
TOTAL SEATS AVAILABLE: 1200
TIME: 12am


TRAIN NAME:  SHRI SHAKTI EXPRESS
DESTINATION:  DELHI TO KATRA 
TRAIN NUMBER:  22461
TOTAL SEATS AVAILABLE: 1000
TIME: 9pm



Press "ENTER" for APPLICATION...

 RAILWAY RESERVATION SYSTEM 
        ______________________________ 
        1. TO ADD TRAIN 
        2. TO DISPLAY TRAINS 
        3. TO RESERVE SEAT 
        4. TO CANCEL THE RESERVED SEAT 
        5. TO DELETE A TRAIN 
        6. TO UPDATE TIME OF A TRAIN  
        7. TO EXIT THE PROGRAM 


Enter Task No:1


Enter train Name: golden chariot
Enter destination of train : bengaluru to mysuru
Enter train number: 12431
enter Total seats: 1500
Enter time: 4pm

train Added Successfully...


Press "ENTER" for APPLICATION.....

 RAILWAY RESERVATION SYSTEM 
        ______________________________ 
        1. TO ADD TRAIN 
        2. TO DISPLAY TRAINS 
        3. TO RESERVE SEAT 
        4. TO CANCEL THE RESERVED SEAT 
        5. TO DELETE A TRAIN 
        6. TO UPDATE TIME OF A TRAIN  
        7. TO EXIT THE PROGRAM 


Enter Task No:2


TRAIN NAME:  deccan odyssey
DESTINATION:  mumbai to ratnagiri
TRAIN NUMBER:  10101
TOTAL SEATS AVAILABLE: 1300
TIME: 6pm


TRAIN NAME:  SHATABDI EXPRESS
DESTINATION:  DELHI TO CHANDIGARH
TRAIN NUMBER:  12045
TOTAL SEATS AVAILABLE: 1500
TIME: 5PM


TRAIN NAME:  DECCAN QUEEN EXPRESS
DESTINATION:  MUMBAI TO PUNE
TRAIN NUMBER:  12123
TOTAL SEATS AVAILABLE: 1232
TIME: 4AM


TRAIN NAME:  DURONTO EXPRESS
DESTINATION:  DELHI TO HOWRAH
TRAIN NUMBER:  12273
TOTAL SEATS AVAILABLE: 1000
TIME: 3AM


TRAIN NAME:  TAJ EXPRESS
DESTINATION:  DELHI TO AGRA
TRAIN NUMBER:  12279
TOTAL SEATS AVAILABLE: 1200
TIME: 2PM


TRAIN NAME:  palace on wheels
DESTINATION:  delhi to agra
TRAIN NUMBER:  12301
TOTAL SEATS AVAILABLE: 1200
TIME: 3pm


TRAIN NAME:  golden chariot
DESTINATION:  bengaluru to mysuru
TRAIN NUMBER:  12431
TOTAL SEATS AVAILABLE: 1500
TIME: 4pm


TRAIN NAME:  MAHARAJAS EXPRESS
DESTINATION:  DELHI TO MUMBAI
TRAIN NUMBER:  16191
TOTAL SEATS AVAILABLE: 1200
TIME: 6PM


TRAIN NAME:  vande bharat express
DESTINATION:  delhi to varanasi
TRAIN NUMBER:  22435
TOTAL SEATS AVAILABLE: 1200
TIME: 12am


TRAIN NAME:  SHRI SHAKTI EXPRESS
DESTINATION:  DELHI TO KATRA 
TRAIN NUMBER:  22461
TOTAL SEATS AVAILABLE: 1000
TIME: 9pm



Press "ENTER" for APPLICATION...

 RAILWAY RESERVATION SYSTEM 
        ______________________________ 
        1. TO ADD TRAIN 
        2. TO DISPLAY TRAINS 
        3. TO RESERVE SEAT 
        4. TO CANCEL THE RESERVED SEAT 
        5. TO DELETE A TRAIN 
        6. TO UPDATE TIME OF A TRAIN  
        7. TO EXIT THE PROGRAM 


Enter Task No:7


Thank you. and have a great day ahead.. ..'''







        





    
