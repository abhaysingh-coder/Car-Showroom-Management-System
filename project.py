import mysql.connector as sql
c=sql.connect(host='localhost' ,user='root' ,passwd='Abhay12345' ,database='automobiles')
if c.is_connected():
    print("successfull")
cu=c.cursor()
#for servicing of your car
def service_station():
    creatable="create table if not exists services_details(customer_name varchar(20),car_no varchar(15),car_model varchar(10),date_of_event date,date_of_return date,amount_deposited int(7),cost int(7),change_return int(7))"
    cu.execute(creatable)
    c_no=input("Enter car no")
    c_name=input("Enter customer name")
    c_model=input("Enter car model")
    print("Select the service time")
    print("""
          Press 1 for 1st service
          Press 2 for 2nd service
          Press 3 for 3rd service
          Press 4 for 4th service
          Press 5 for 5th service""")
    s1,s2,s3,s4,s5=0,3000,5000,7500,10000
    c_serv=int(input("Enter service time"))
    if c_serv==1:
        c_amount=int(input("Enter amount given by the customer"))
        cost=s1
        change=c_amount-s1
    elif c_serv==2:
        c_amount=int(input("Enter amount given by the customer"))
        cost=s2
        change=c_amount-s2
    elif c_serv==3:
        cost=s3
        c_amount=int(input("Enter amount given by the customer"))
        change=c_amount-s3
    elif c_serv==4:
        cost=s4
        c_amount=int(input("Enter amount given by the customer"))
        change=c_amount-s4
    elif c_serv==5:
        cost=s5
        c_amount=int(input("Enter amount given by the customer"))
        change=c_amount-s5
    d_acc=input("Enter service date")
    d_ret=input("Enter return date")
    table_ins="""insert into services_details(customer_name,car_no,car_model,date_of_event,date_of_return,amount_deposited,cost,change_return)
               values('{}','{}','{}','{}','{}',{},{},{})""".format(c_name,c_no,c_model,d_acc,d_ret,c_amount,cost,change)
    cu.execute(table_ins)
    c.commit()
    print("car is given for servicing")



#for renting a car
def renting():
    creatable="create table if not exists rental_details(car_no varchar(16),customer_name varchar(25),car_type varchar(20),charges int(9),duration varchar(11),date_of_renting date,date_of_returning date)"
    cu.execute(creatable)
    c_no=input("Enter car no")
    c_name=input("Enter customer name")
    print("""
          Select the type of car
          Press 1 for mini cab (2-3 people)
          Press 2 for midium size car(3-5 people)
          Press 3 for full size car (5-7 people)""")
    c_type=int(input("Enter your car Selection"))
    c1,c2,c3="mini cab","medium size car","full size car"
    if c_type==1:
        typ=c1
        print("""
            charges according to duration
            Press 1 for days(2500 per day)
            Press 2 for months(30000 per month""")
        time_dur=int(input("Enter your choice of time"))
        if time_dur==1:
            days=int(input("Enter number of days"))
            dur=str(days)+"days"
            charges=days*2500
        else:
            month=int(input("Enter no of months"))
            dur=str(month)+"months"
            charges=month*30000
    if c_type==2:
        typ=c2
        print("""
            charges according to duration
            Press 1 for days(4000 per day)
            Press 2 for months(50000 per month""")
        time_dur=int(input("Enter your choice of time"))
        if time_dur==1:
            days=int(input("Enter number of days"))
            dur=str(days)+"days"
            charges=days*2500
        else:
            month=int(input("Enter no of months"))
            dur=str(month)+"months"
            charges=month*30000
    if c_type==3:
        typ=c3
        print("""
            charges according to duration
            Press 1 for days(5000 per day)
            Press 2 for months(70000 per month""")
        time_dur=int(input("Enter your choice of time"))
        if time_dur==1:
            days=int(input("Enter number of days"))
            dur=str(days)+"days"
            charges=days*2500
        else:
            month=int(input("Enter no of months"))
            dur=str(month)+"months"
            charges=month*30000
    rdate=input("Enter date of renting")
    retdate=input("Enter date of return of car")
    tinser="""insert into rental_details(car_no,customer_name,car_type,charges,duration,date_of_renting,date_of_returning)
           values('{}','{}','{}',{},'{}','{}','{}')""".format(c_no,c_name,typ,charges,dur,rdate,retdate)
    cu.execute(tinser)
    c.commit()
    print("car is rented successfully ")
#for customers to buy a car 
def buying():
    creatable="""create table if not exists selling_records(customer_name varchar(25),type_of_car char(20),model_name varchar(5),cost int(8),
              date_of_trade date)"""
    cu.execute(creatable)
    c_name=input("Enter customer name")
    print("""
          Select the type of car
          Press 1 for new car
          Press 2 for second hand car""")
    ch=int(input("Enter the type of car"))
    t1,t2="new car","second hand car"
    if ch==1:
        typc=t1
        print("""
              Select model
              Press 1 for IVC (cost 140000)
              Press 2 for RMX (cost 160000)
              Press 3 for ZUV (cost 150000) 
              Press 4 for TAL  (cost 220000)""") 
        mc=int(input("Enter the model of car"))
        if  mc==1:
            md="IVC"
            cost=140000
        if  mc==2:
            md="RMX"
            cost=160000
        if  mc==3:
            md="ZUV"
            cost=150000
        if mc==4:
            md="TAL"
            cost=220000
    if ch==2:
        typc=t2
        print("      Enter car details")
        md=input("Enter model name")
        cost=int(input("Enter selling price"))
    dtr=input("Enter date of trade")
    ins="insert into selling_records(customer_name,type_of_car,model_name,cost,date_of_trade)values('{}','{}','{}',{},'{}')".format(c_name,typc,md,cost,dtr)
    cu.execute(ins)
    c.commit()
    print("car is sold successfully")
#for customers to sell their car
def selling():
    creatable="""create table if not exists second_hand_buying_records(customer_name varchar(25),model_name varchar(5),estimated_sp int(8),date_of_first_purchase date,
              date_of_trade date)"""
    cu.execute(creatable)
    c_name=input("Enter customer name")
    mdname=input("Enter model name")
    esp=int(input("Enter estimated selling price"))
    df=input("Enter date of first purchase")
    dt=input("Enter date of purchase")
    insert="""insert into second_hand_buying_records(customer_name,model_name,estimated_sp,
            date_of_first_purchase,date_of_trade)values('{}','{}',{},'{}','{}')""".format(c_name,mdname,esp,df,dt)
    cu.execute(insert)
    c.commit()
    print("car is successfully sold here")
while True:
    print("""Select your choice
          Press 1 for servicing
          Press 2 for renting a car
          Press 3 for buying a car
          Press 4 for selling a car
          Press 5 to exit""")
    choice=int(input("Enter your choice"))
    if choice==1:
        service_station()
    elif choice==2:
        renting()
    elif choice==3:
        buying()
    elif choice==4:
        selling()
    elif choice==5:
        break
print("you have leaved the program")
