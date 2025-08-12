import os
import customer
import bank

bank = bank.Bank()

isAccountExist = False

while (True):
    if isAccountExist == False:
        if len(bank.customers) <= 0:
            command = int(input("Müşteri olmak için lütfen 1'e basınız: "))
            if command == 1:
                name = input("Adınız: ")
                password = input("şifreniz: ")
                location = input("Yasadiginiz yer: ")
                job = input("isiniz: ")

                res = bank.createCustomer(name, password, location, job)
                if res == True:
                    print("Hesabınız oluşturuldu")
                    isAccountExist = True
                else:
                    print("Hesap oluşturulurken hata meydana geldi")
                    isAccountExist = False
                os.system("cls")
            else:
                print("Geçersiz işlem yapıldı, uygulamadan çıkılıyor")
                quit()
                
        else:
            while(True):
                print("""
                    1-) Giriş Yap
                    2-) Hesap Oluştur
                    3-) Şifremi unuttum
                """)

                command = int(input("Seçiminiz nedir: "))
                if command == 1:
                    name = input("Adınız: ")
                    password = input("Şifreniz: ")
                    res = bank.loginCustomer(name, password)
                    if res == True:
                        print("Giriş başarılı. Hoşgeldin {}".format(name))
                        isAccountExist = True
                        os.system("cls")
                        break
                    else:
                        print("Kullanıcı bulunamadı.")
                        os.system("cls")

                elif command == 2:
                    name = input("Adınız: ")
                    password = input("şifreniz: ")
                    location = input("Yasadiginiz yer: ")
                    job = input("isiniz: ")

                    res = bank.createCustomer(name, password, location, job)
                    if res == True:
                        print("Hesabınız oluşturuldu")
                        isAccountExist = True
                        os.system("cls")
                        break
                    else:
                        print("Hesabınız oluşturulurken hata meydana geldi")
                        isAccountExist = False
                        break

                elif command == 3:
                    name = input("Adınızı girin: ")
                    newPassword = input("Yeni şifre: ")
                    # Kullanıcı var mı yok mu onun kontrolü yapılıp sonra şifre değiştirilebilir
                    res = bank.forgotPassword(name, newPassword)
                    if res == True:
                        print("Şifreniz değiştirildi")
                        break
                    else:
                        print("Kullanıcı bulunamadı")
    else:
        while(isAccountExist):
            print("""İşlem Seçiniz
                1-) Para Ekle
                2-) Para Çek
                3-) Para Transferi
                4-) Bilgilerim
                5-) Çıkış
            """)
            choose = int(input("İşleminiz nedir: "))
            os.system("cls")
            if choose == 1:
                money = float(input("Eklenecek miktarı yazınız: "))
                res =  bank.addMoney(money)
                if res == True:
                    print("Hesabınza para yatırıldı")
                else:
                    print("İşlem sırasında bir hata meydana geldi")
            
            if choose == 2:
                money = float(input("Çekilecek miktarı yazınız: "))
                res = bank.withdrawMoney(money)
                if res == True:
                    print("Hesabınızdan para çekildi")
                else:
                    print("İşlem sırasında bir hata meydana geldi")


            if choose == 3:
                # Alıcının adı yazıldıktan sonra check işlemi olsun
                # Cehck işlemi eğer true ise işleme devam etsin yoksa break ile bitsin
                recipientIBAN = int(input("Alıcının IBANI'nı giriniz: "))
                money = float(input("Miktarı giriniz: "))
                bank.moneyTransfer(recipientName, money)

            if choose == 4:
                bank.getInformation()

            if choose == 5:
                bank.logoutUser()
                isAccountExist = False
            

