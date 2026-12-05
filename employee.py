class Employee:
    def __int__(self, employee_id, name,email):
        self.employee_id=employee_id
        self.name=name
        self.email=email

    def display_details(self):
        return{
            "employee_id":self.employee_id,
            "name":self.name,
            "email":self.email
        }