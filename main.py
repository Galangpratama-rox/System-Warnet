import mysql.connector
import hashlib
import time

try :
    mydb = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Viona123",
        database = "dbwarnet"
    )
except mysql.connector.Error as err:
    print("Eror Code : ", err.errno)
    print("Message : ",err.msg)

mycursor = mydb.cursor()
def register():
    username = str(input("Masukkan Username : "))
    sql = ("SELECT * FROM users WHERE username = %s")
    value = (username,)
    mycursor.execute(sql, value)
    data = mycursor.fetchone()
    mycursor.fetchall()
    if data is None:
        password = str(input("Masukkan Password : "))
        hash_password = hashlib.sha256(password.encode()).hexdigest()
        no_telepon = str(input("Masukkan Nomor handphone : "))
        while len(no_telepon) > 13 or len(no_telepon) < 11 :
            print("Nomor Telepon tidak valid!")
            no_telepon = str(input("Masukkan Nomor Handphone : "))
        sql = ("INSERT INTO users (username, password, telepon) VALUES(%s,%s,%s)")
        val = (username, hash_password, no_telepon)
        mycursor.execute(sql,val)
        mydb.commit()
    else :
        print("Username Telah Digunakan!")

def login():
    username = str(input("Masukkan Username : "))
    password = str(input("Masukkan Password : "))
    hash_password = hashlib.sha256(password.encode()).hexdigest()
    sql = ("SELECT * FROM users WHERE username = %s AND password = %s")
    values = (username, hash_password)
    mycursor.execute(sql,values)
    data = mycursor.fetchone()
    mycursor.fetchall()

    if data is None:
        print("Username atau password salah")
    else:
        user_db = data[1]
        pass_db = data[2]
        saldo_db = data[4]
        print(f"Selamat Datang {user_db}")
        print(f"Sisa Saldo : {saldo_db}")
        return user_db
username = ""
running = True
menu_login = False
harga = 5000
while running:
    print("|==========================|")
    print("|   SISTEM WARNET GALANG   |")
    print("|==========================|")
    print("|1. Register Member        |")
    print("|2. Login Member           |")
    print("|3. Lihat Data             |")
    print("|4. Exit                   |")
    print("|==========================|")
    option = int(input("Pilih Opsi : "))
    if option == 1:
        register()
    elif option == 2:
        username = login()
        if username is None:
            menu_login = False
        else:
            menu_login = True
    elif option == 3:
        mycursor.execute("SELECT * FROM users")
        data = mycursor.fetchall()
        for i in data :
            print(i)
    elif option == 4:
        running = False
    else:
        print("Masukkan Option yang sesuai!!!")

    while menu_login:
        print("|======================|")
        print("|      MENU USER       |")
        print("|======================|")
        print("|1. Top Up Saldo       |")
        print("|2. Mulai Warnet       |")
        print("|3. Cek Saldo          |")
        print("|4. Riwayat            |")
        print("|5. Log out            |")
        print("|======================|")
        option_user = int(input("Masukkan Pilihan : "))
        if option_user == 1:
            #Logic Login
            sql = ("SELECT * FROM users WHERE username = %s")
            value = (username,)
            mycursor.execute(sql,value)
            data = mycursor.fetchone()
            sisa_saldo = data[4]
            print("Sisa Saldo Anda : ", sisa_saldo)
            mycursor.fetchall()

            #Logic Top Up
            top_up = int(input("Masukkan Jumlah : "))
            top_up += sisa_saldo
            sql = ("UPDATE users SET saldo = %s WHERE username = %s")
            value = (top_up, username)
            mycursor.execute(sql, value)
            mydb.commit()
        elif option_user == 2:
            #Logic Start
            sql = ("SELECT * FROM users WHERE username = %s")
            val = (username,)
            mycursor.execute(sql,val)
            data = mycursor.fetchone()
            saldo = data[4]
            mycursor.fetchall()
            if saldo < 4000:
                print("Saldo Tidak Cukup!!")
            else:
                print("Warnet Dimulai!")
                waktu_mulai = time.time()
                input("Enter jika sudah selesai : ")
                waktu_berakhir = time.time()
                durasi = (int(waktu_mulai - waktu_berakhir )/60 )
                total_biaya = durasi * harga

                print(f"Durasi {durasi}")
                print(f"Harga {total_biaya}")

        elif option_user == 3 :
            sql = ("SELECT * FROM users WHERE username = %s")
            value = (username,)
            mycursor.execute(sql , value)
            data = mycursor.fetchone()
            sisa_saldo = data[4]
            print("Sisal Saldo Anda : ",sisa_saldo)
            mycursor.fetchall()
        elif option_user == 4:
            print("")
        elif option_user == 5:
            print("0Logout")
            menu_login = False