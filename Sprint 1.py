# Topic: Financial Risk Modeling system

# Milestone 1
# python implementation(minimal prototype)


class Borrower:
    def __init__(self,name,credit,income):
        self.name = name
        self.credit = credit
        self.income = income

class Loan:
    def __init__(self,amount,interest_rate):
        self.amount = amount
        self.interest_rate = interest_rate

class RiskSystem:
    def __init__(self):
        self.records=[]
    def add_application(self,borrower,loan):
        #Encapsulation:grouping data into single state
        application={"borrower":borrower,"loan":loan}
        self.records.append(application)
        print(f"Application for {borrower.name} recorded")

#simple execution(input/output)
    if __name__=="__main__":
        system=RiskSystem()
        user=Borrower("John",100,10000)
        loan=Loan(10000,0.01)
        system.add_application(loan)



#Milestone 2
#python implementation(multi-object system)

class MoneyLoan:
    def __init__(self,amount):
        self.amount = amount

    def get_risk_multiplier(self):#Base method for polymorphism
        return 1

class Mortgage(MoneyLoan):
    def get_risk_multiplier(self):
        return 0.8#lower risk because it is secured by property

class PersonLoan(MoneyLoan):
    def get_risk_multiplier(self):
        return 1.5# Higher risk because it is unsecured

class RiskAssessor:
    @staticmethod
    def evaluate(borrower,loan):
        #conditional logic and interaction
        base_score=borrower.credit*borrower.income
        risk_weight=loan.get_risk_multiplier()
        final_score=base_score/risk_weight
        return final_score

#execution
if __name__=="__main__":
    client=Borrower("John",100,10000)
    loan=Loan(10000,0.01)
    mortgage=MoneyLoan(10000)
    person_loan=PersonLoan(10000)
    result=RiskAssessor.evaluate(client,MoneyLoan)
    print(f"Risk Assessment for {client.name}:{result}")





