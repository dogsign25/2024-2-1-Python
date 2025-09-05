class Account:
    def __init__(self,name,amount):
        self.name = name
        self.__balance = amount

    def __str__(self):
        return f"예금주: {self.name}, 잔고: {self.__balance}"
    
    def __info(self):
        print('\t',self)        

    def withdraw(self, amount):
        self.__balance -= amount
        print(f"출금 {amount}원")
        self.__info()

    def deposit(self, amount):
        self.__balance += amount
        print(f"입금 {amount}원")
        self.__info()   

acc = Account('E 은행', 100000)
print(acc)
acc.deposit(5000)
acc.withdraw(10000)