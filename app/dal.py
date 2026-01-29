from typing import List, Dict, Any
from db import get_db_connection
conn = get_db_connection()




def get_customers_by_credit_limit_range():
    """Return customers with credit limits outside the normal range."""
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        '''
    select customerName, creditLimit
    from classicmodels.customers
    where creditLimit < 10000 or creditLimit > 100000;'''
    )
    result = cursor.fetchall()
    print(result)
    return result

def get_orders_with_null_comments():
    """Return orders that have null comments."""

    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
    select orderNumber, comments
    from orders
    where comments is null
    order by orderDate;
    ''')

    result = cursor.fetchall()
    return result
    

def get_first_5_customers():
    """Return the first 5 customers."""

    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
    select customerName, contactLastName, contactFirstName
    from customers
    order by contactLastName
    limit 5;
    ''')
    result = cursor.fetchall()
    return result
    

def get_payments_total_and_average():
    """Return total and average payment amounts."""
    
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
    select sum(payments.amount) as sum0, avg(payments.amount) as avg1, min(payments.amount) as min2, max(payments.amount) as max3
    from payments;
    ''')

    result = cursor.fetchall()
    return result

def get_employees_with_office_phone():
    """Return employees with their office phone numbers."""
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
    select employees.firstName, employees.lastName, offices.phone
    from employees
    left join offices on employees.officeCode=offices.officeCode;
    ''')
    result = cursor.fetchall()
    return result

def get_customers_with_shipping_dates():
    """Return customers with their order shipping dates."""
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
    select customers.customerName, orders.orderDate
    from customers
    join orders on customers.customerNumber= orders.customerNumber;
    ''')
    result = cursor.fetchall()
    return result

def get_customer_quantity_per_order():
    """Return customer name and quantity for each order."""
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
    select customers.customerName, SUM(orderdetails.quantityOrdered) as sum1
    from customers
    join orders on customers.customerNumber = orders.customerNumber
    join orderdetails on orders.orderNumber = orderdetails.orderNumber
    group by customers.customerName, orders.orderNumber
    order by customers.customerName;
    ''')
    result = cursor.fetchall()
    return result 

def get_customers_payments_by_lastname_pattern(pattern: str = "son"):
    """Return customers and payments for last names matching pattern."""
    cursor = conn.cursor(dictionary=True)
    cursor.execute('''
    select customers.customerName, employees.firstName, sum(payments.amount) as total
    from customers
    join employees on customers.salesRepEmployeeNumber=employees.employeeNumber
    join payments on customers.customerNumber=payments.customerNumber
    where customers.customerName like '%Mu%' or customers.customerName like '%ly%'
    group by customers.customerName, employees.firstName
    order by total desc;
    ''')
    result = cursor.fetchall()
    return result
