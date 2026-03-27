import mysql.connector
from tabulate import tabulate


mydatabase=mysql.connector.connect(
    host='localhost',
    user='root',
    password='6358',
     database='pr_1'
)

mycursor=mydatabase.cursor()

sql='''CREATE TABLE IF NOT EXISTS USAGE_DATA  (id INT PRIMARY KEY AUTO_INCREMENT,
DATE_ DATE,
APP_NAME VARCHAR(100),
USAGE_MINUTES BIGINT)'''
mycursor.execute(sql)
# mydatabase.close()


def add_usage():
    date=input("ENTER YOUR DATE:")
    app=input("ENTER YOUR APP NAME:")
    min=input("ENTER THE USAGE MINUTES:")
    data=(''' INSERT INTO USAGE_DATA(DATE_,APP_NAME,USAGE_MINUTES)
    values (%s,%s,%s)''')
    val=[date,app,min]
    mycursor.execute(data,val)
    mydatabase.commit()
    print("Added Successfully")


def edit_usage():
    upd_date=input("ENTER THE DATE YOU WANT TO CHANGE:")
    upd_app=input("ENTER THE APP NAME :")
    upd_min=input("ENTER NEW USAGE MINUTES :")
    mycursor.execute("""
        UPDATE USAGE_DATA
        SET USAGE_MINUTES = %s
        WHERE DATE_ = %s AND APP_NAME = %s
    """, (upd_min, upd_date,upd_app))
    mydatabase.commit()
    if mycursor.rowcount:
        print("Updated ")
    else:
        print("NO record Found ")

def Delete_usage():
    del_date=input("ENTER YOUR DATE YOU WANT TO DELETE :")
    del_app=input("ENTER YOUR APP NAME :")
    mycursor.execute("""
        DELETE FROM USAGE_DATA
        WHERE DATE_ = %s AND APP_NAME = %s
    """,(del_date,del_app))
    
    mydatabase.commit()
    if mycursor.rowcount:
        print("deleted succussfully" )
    else:
        print("No Record Found" )

def Reset():
    res_val='TRUNCATE TABLE USAGE_DATA'
    mycursor.execute(res_val)
    mydatabase.commit()
    print("ALL CLEARED   !")



def Show_All():
    mycursor.execute("SELECT * FROM USAGE_DATA")
    rows = mycursor.fetchall()

    headers = ["ID", "DATE", "APP_NAME", "MINUTES"]
    print("\n=== USAGE REPORT ===")
    print(tabulate(rows, headers=headers, tablefmt="grid"))

def Daily_Report():
    mycursor.execute("""
        SELECT DATE_, SUM(USAGE_MINUTES)
        FROM USAGE_DATA
        GROUP BY DATE_
        ORDER BY DATE_
    """)

    rows = mycursor.fetchall()
    headers = ["DATE", "TOTAL MINUTES"]

    print("\n=== DAY-WISE USAGE ===")
    print(tabulate(rows, headers=headers, tablefmt="grid"))


def App_Wise_Usage():
    mycursor.execute("""
        SELECT APP_NAME, SUM(USAGE_MINUTES)
        FROM USAGE_DATA
        GROUP BY APP_NAME
        ORDER BY SUM(USAGE_MINUTES) DESC
    """)

    rows = mycursor.fetchall()
    headers = ["APP NAME", "TOTAL MINUTES"]

    print("\n=== APP-WISE USAGE ===")
    print(tabulate(rows, headers=headers, tablefmt="grid"))



def Exit():
    print("Exited")
    exit()
    

while True:
    print("\n====phone usage tracker====")
    print("1.ADD USAGE")
    print("2.Edit USAGE")
    print("3.Delete USAGE")
    print("4.day-wise-report")
    print("5.APP-Wise-Usage")
    print("6.Show All")
    print("7.Reset Table")
    print("8.Exit")

    choice=int(input("Enter Your Input"))

    if choice==1:
        add_usage()
    elif choice==2:
        edit_usage()
    elif choice==3:
        Delete_usage()
    elif choice==4:
        Daily_Report()
    elif choice==5:
        App_Wise_Usage()
    elif choice==6:
        Show_All()
    elif choice==7:
        Reset()
    elif choice==8:
        Exit()
    else:
        print("invalid Input")





