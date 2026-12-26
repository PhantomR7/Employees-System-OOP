from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, emp_id : str, name : str, base_pay :  float ):
        if not emp_id.strip():
            raise ValueError("ID tidak boleh kosong")
        self.emp_id = emp_id.strip()

        if not name.strip():
            raise ValueError("Nama tidak boleh kosong!")
        self.name = name.strip()

        self.__base_pay = 0.0
        self.base_pay = base_pay

    @property
    def base_pay(self) -> float:
        return self.__base_pay

    @base_pay.setter
    def base_pay(self, changes : float) -> None:
        if changes < 0 :
            raise ValueError("Angka tidak boleh dibawah angka 0")
        self.__base_pay = changes

    @abstractmethod
    def calculate_compensation(self) -> float:
        pass

    def info(self) -> str:
        return f"[{self.emp_id}] {self.name} - Tarif Dasar: Rp {self.__base_pay:,.0f}"

class FullTimeEmployee(Employee):
    def __init__(self, emp_id : str, name : str, base_pay :  float, allowance: float ):
        super().__init__(emp_id,name,base_pay)
        self.__allowance = 0.0
        self.allowance = allowance

    @property
    def allowance(self) -> float:
        return self.__allowance
    
    @allowance.setter
    def allowance(self, changes : float) -> None:
        if changes < 0 :
            raise ValueError("Angka tidak boleh dibawah angka 0")
        self.__allowance = changes

    def calculate_compensation(self) -> float:
        return self.base_pay + self.__allowance

    def info(self) -> str:
        base_info = super().info()
        return f"{base_info} \n[Full-Time] - Total Allowance : {self.__allowance:,.0f} \nTotal Kompensasi Rp {self.calculate_compensation():,.0f}"

class FreelanceEmployee(Employee):
    def __init__(self, emp_id : str, name : str, base_pay :  float, hours_worked: int ):
        super().__init__(emp_id,name,base_pay)
        self.__hours_worked = 0
        self.hours_worked = hours_worked

    @property
    def hours_worked(self) -> int:
        return self.__hours_worked

    @hours_worked.setter
    def hours_worked(self, changes : int) -> None:
        if changes < 0 :
            raise ValueError("Angka tidak boleh dibawah angka 0")
        self.__hours_worked = changes

    def calculate_compensation(self) -> float:
        return self.hours_worked * self.base_pay

    def info(self) -> str:
        freelance_info = super().info()
        return f"{freelance_info} \n[Freelance] - Total Hours Worked : {self.hours_worked} \nTotal Kompensasi Rp {self.calculate_compensation():,.0f}"

#OBJECTS

freelance = FreelanceEmployee("emp-01", "Budi Hartono", 1000000, 8)
print(freelance.hours_worked)
freelance.hours_worked = 6
print(freelance.hours_worked)
print(freelance.info())

print("\n")

fulltime = FullTimeEmployee("emp-02", "Sinta Martini", 6000000, 4000000)
print(fulltime.allowance)
fulltime.allowance = 3000000
print(fulltime.allowance)
print(fulltime.info())