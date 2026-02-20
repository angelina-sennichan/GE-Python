def calculate_net_salary(gross, tax_rate):
    tax = gross * (tax_rate / 100)
    salary_after_tax_reduction = gross - tax
    return salary_after_tax_reduction

net_salary = calculate_net_salary(50000, 10)
print(net_salary)
