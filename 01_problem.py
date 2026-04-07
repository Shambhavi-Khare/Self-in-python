class programmer:
    company="Microsoft"
    def __init__(self,name,salary,pin):
        self.name=name 
        self.salary=salary
        self.pin=pin

p=programmer("Shubhi",150000,482003)
print(p.name,p.salary,p.company,p.pin)

r=programmer("Ruhi",150000,482003)
print(r.name,r.salary,r.company,r.pin)