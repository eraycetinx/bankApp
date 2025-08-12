import customer

class Bank:
    def __init__(self):
        self.customers = list()
        self.loginedUser = list()
    
    def withdrawMoney(self, money: float) -> bool:
        if len(self.loginedUser) > 0:
            if self.loginedUser[0].money > money:
                self.loginedUser[0].money -= money
                return True
            else:
                return False
        else:
            return False

    def addMoney(self, money: float) -> bool:
        if len(self.loginedUser) > 0:
            self.loginedUser[0].money += money
            return True
        else:
            return False
    
    def moneyTransfer(self,recipientIBAN: int, money: float):
        if len(self.loginedUser) > 0:
            if self.loginedUser[0].money < money:
                print("yetersiz para")
            
            for user in self.customers:
                if user.IBAN == recipientIBAN:
                    self.loginedUser[0].money -= money
                    user.money += money
        else:
            print("Giriş yapın")

    def createCustomer(self, name: str, password: str, location: str, job: str) -> bool:
        user = customer.Customer(name,password,location,job)
        addedUser = self.customers.append(user)
        for isUserExist in self.customers:
            if isUserExist.name == name:
                return False
            else:
                user = customer.Customer(name,password,location,job)
                addedUser = self.customers.append(user)
                self.loginedUser.append(user)
                return True

    def loginCustomer(self, name: str, password: str) -> bool:
        users = self.customers
        for user in users:
            if name == user.name and password == user.password:
                self.loginedUser.append(user)
                return True
            else:
                return False
    def forgotPassword(self,name: str, newPassword: str) -> bool:
        for user in self.customers:
            if user.name == name:
                user.password = newPassword
                return True
            else:
                return False
    def logoutUser(self)->bool:
        if len(self.loginedUser) > 0:
            self.loginedUser.clear()
            return True
        else:
            return False
    def getInformation(self):
        print("İsim: {} location: {} job: {} money: {} IBAN: {}".format(self.loginedUser[0].name, self.loginedUser[0].location, self.loginedUser[0].job, self.loginedUser[0].money, self.loginedUser[0].IBAN))
