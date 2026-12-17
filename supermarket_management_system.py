# ---------- SUPER MARKET MANAGEMENT SYSTEM ----------

from mysql import connector

def get_connector():
    conn = connector.connect(
        user = '****',
        password = '****',
        host = '*********',
        port = '****',
        database = 'my_supermarket_db'
    )

    return conn

# ---------- ADD NEW PRODUCT ----------

def add_product():
    print("\n---------- ADD NEW PRODUCT ----------")
    conn = get_connector()
    cursor = conn.cursor()

    product_id = int(input("Enter Product ID : "))
    product_name = input("Enter Product Name : ")
    category = input("Enter Category : ")
    price = int(input("Enter Price : "))
    stock_quantity = int(input("Enter Stock Quantity : "))
    supplier_name = input("Enter Supplier Name : ")

    query = "insert into products values (%s,%s,%s,%s,%s,%s)"
    values = (product_id,product_name,category,price,stock_quantity,supplier_name)

    cursor.execute(query,values)
    conn.commit()
    print("\nNew Product Added Successfully")

# ---------- UPDATE PRODUCT ----------

def update_product():
    while True:
        print("\n---------- UPDATE PRODUCT ----------")
        print("1. Product Name \n2. Category \n3. Price \n4. Stock Quantity \n5. Supplier Name \n\n0. Exit")

        option = int(input("\nEnter option what you want to update : "))

        conn = get_connector()
        cursor = conn.cursor()

        if option == 1:
            print("\n----- UPDATE PRODUCT NAME -----")
            product_id = int(input("Enter Product ID : "))
            product_name = input("Enter Product New Name : ")

            cursor.execute("update products set product_name = %s where product_id = %s",(product_name, product_id))
            conn.commit()
            if cursor.rowcount > 0:
                print("\nProduct Name Updated Successfully")
            else:
                print("\nProduct ID Not Found!")

        elif option == 2:
            print("\n----- UPDATE CATEGORY -----")
            product_id = int(input("Enter Product ID : "))
            category = input("Enter New Category : ")

            cursor.execute("update products set category = %s where product_id = %s",(category, product_id))
            conn.commit()
            if cursor.rowcount > 0:
                print("\nCategory Updated Successfully")
            else:
                print("\nProduct ID Not Found!")

        elif option == 3:
            print("\n----- UPDATE PRICE -----")
            product_id = int(input("Enter Product ID : "))
            price = int(input("Enter New Price : "))

            cursor.execute("update products set price = %s where product_id = %s",(price, product_id))
            conn.commit()
            if cursor.rowcount > 0:
                print("\nPrice Updated Successfully")
            else:
                print("\nProduct ID Not Found!")

        elif option == 4:
            print("\n----- UPDATE STOCK QUANTITY -----")
            product_id = int(input("Enter Product ID : "))
            stock_quantity = int(input("Enter Stock Quantity : "))

            cursor.execute("update products set stock_quantity = %s where product_id = %s",(stock_quantity, product_id))
            conn.commit()
            if cursor.rowcount > 0:
                print("\nStock Quantity Updated Successfully")
            else:
                print("\nProduct ID Not Found!")

        elif option == 5:
            print("\n----- UPDATE SUPPLIER NAME -----")
            product_id = int(input("Enter Product ID : "))
            supplier_name = input("Enter Supplier Name : ")

            cursor.execute("update products set supplier_name = %s where product_id = %s",(supplier_name, product_id))
            conn.commit()
            if cursor.rowcount > 0:
                print("\nSupplier Name Updated Successfully")
            else:
                print("\nProduct ID Not Found!")

        elif option == 0:
            print("\nExit From Update...")
            break

        else:
            print("\nInvalid Option! Please Enter Option Between 0 and 5")

# ---------- DELETE PRODUCT ----------

def delete_product():
    print("\n---------- DELETE PRODUCT ----------")
    product_id = int(input("Enter Product ID : "))

    conn = get_connector()
    cursor = conn.cursor()

    cursor.execute("delete from products where product_id = %s",(product_id,))
    conn.commit()
    print("\nProduct Deleted Successfully")

# ---------- VIWE ALL PRODUCTS ----------

def view_all_products():
    print("-"*43,"VIEW ALL PRODUCTS","-"*43)
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select * from products")
    records = cursor.fetchall()

    print(f"{'Product ID':<15}{'Product Name':<18}{'Category':<20}{'Price':<12}{'Stock Quantity':<20}{'Supplier Name'}")
    print("-"*105)
    for data in records:
        print(f"{data['product_id']:<15}{data['product_name']:<18}{data['category']:<20}{data['price']:<12}{data['stock_quantity']:<20}{data['supplier_name']}")

# ---------- SEARCH PRODUCT ----------

def search_product():
    print("\n---------- SEARCH PRODUCT ----------")
    product_id = int(input("Enter Product ID : "))
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select * from products where product_id = %s",(product_id,))
    records = cursor.fetchall()

    if not records:
        print("Product ID Not Found!")
        return

    print("-"*105)
    print(f"{'Product ID':<15}{'Product Name':<18}{'Category':<20}{'Price':<12}{'Stock Quantity':<20}{'Supplier Name'}")
    print("-"*105)
    for data in records:
        print(f"{data['product_id']:<15}{data['product_name']:<18}{data['category']:<20}{data['price']:<12}{data['stock_quantity']:<20}{data['supplier_name']}")

# ---------- VIEW PRODUCTS BY CATEGORY ----------

def view_products_by_category():
    print("-"*39,"VIEW PRODUCTS BY CATEGORY","-"*39)
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select * from products order by category")
    records = cursor.fetchall()

    print(f"{'Product ID':<15}{'Product Name':<18}{'Category':<20}{'Price':<12}{'Stock Quantity':<20}{'Supplier Name'}")
    print("-"*105)
    for data in records:
        print(f"{data['product_id']:<15}{data['product_name']:<18}{data['category']:<20}{data['price']:<12}{data['stock_quantity']:<20}{data['supplier_name']}")

# ---------- ADD CUSTOMER ----------

def add_customer():
    print("\n---------- ADD CUSTOMER ----------")
    conn = get_connector()
    cursor = conn.cursor()

    customer_id = int(input("Enter Customer ID : "))
    customer_name = input("Enter Customer Name : ")
    phone = input("Enter Phone No. : ")
    city = input("Enter City : ")

    cursor.execute("insert into customers value (%s,%s,%s,%s)",(customer_id,customer_name,phone,city))
    conn.commit()

    print("\nNew Customer Added Successfully")

# ---------- UPDATE CUSTOMER ----------

def update_customer():
    while True:
        print("\n---------- UPDATE CUSTOMER ----------")
        print("1. Customer Name \n2. Phone \n3. City \n\n0. Exit")

        option = int(input("\nEnter option what you want to update : "))
        
        conn = get_connector()
        cursor = conn.cursor()

        if option == 1:
            print("\n----- UPDATE CUSTOMER NAME ----")
            customer_id = int(input("Enter Customer ID : "))
            customer_name = input("Enter Customer New Name : ")

            cursor.execute("update customers set customer_name = %s where customer_id = %s",(customer_name,customer_id))
            conn.commit()
            if cursor.rowcount > 0:
                print("\nCustomer Name Updated Successfully")
            else:
                print("\nCustomers ID Not Found!")
            
        elif option == 2:
            print("\n----- UPDATE PHONE NO -----")
            customer_id = int(input("Enter Customer ID : "))
            phone = int(input("Enter New Phone No. : "))

            cursor.execute("update customers set phone = %s where customer_id = %s",(phone,customer_id))
            conn.commit()
            if cursor.rowcount > 0:
                print("\nPhone No. Updated Successfully")
            else:
                print("\nCustomers ID Not Found!")
            
        elif option == 3:
            print("\n----- UPDATE CITY -----")
            customer_id = int(input("Enter Customer ID : "))
            city = input("Enter New City : ")

            cursor.execute("update customers set city = %s where customer_id = %s",(city,customer_id))
            conn.commit()
            if cursor.rowcount > 0:
                print("\nCity Updated Successfully")
            else:
                print("\nCustomers ID Not Found!")

        elif option == 0:
            print("\nExit From Update...")
            break
        else:
            print("\nInvalid Option! Please Enter Option Between 0 and 3")

# ---------- DELETE CUSTOMER ----------

def delete_customer():
    print("\n---------- DELETE CUSTOMER ----------")
    conn = get_connector()
    cursor = conn.cursor()
    customer_id = int(input("Enter Customer ID : "))

    cursor.execute("select count(*) from sales where customer_id = %s",(customer_id,))
    count = cursor.fetchone()[0]

    if count > 0:
        print("\nCannot Delete Customer! Sales records already exist.")
    else:
        cursor.execute("delete from customers where customer_id = %s",(customer_id,))
        conn.commit()

        if cursor.rowcount > 0:
            print("\nCustomer Deleted Successfully!")
        else:
            print("\nCustomer ID Not Found!")

# ---------- VIEW ALL CUSTOMERS ----------

def view_all_customers():
    print("-"*20,"VIEW ALL CUSTOMERS","-"*20)
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select * from customers")
    records = cursor.fetchall()

    print(f"{'Customer ID':<18}{'Customer Name':<20}{'Phone':<15}{'City'}")
    print("-"*60)
    for data in records:
        print(f"{data['customer_id']:<18}{data['customer_name']:<20}{data['phone']:<15}{data['city']}")

# ---------- ADD SALE ----------

def add_sale():
    print("\n---------- ADD SALE ----------")
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    sale_id = int(input("Enter Sale ID : "))
    customer_id = int(input("Enter Customer ID : "))
    product_id = int(input("Enter Product ID : "))
    quantity = int(input("Enter Quantity : "))
    cursor.execute("select price, stock_quantity from products where product_id = %s",(product_id,))
    data = cursor.fetchone()
    if data is None:
        print("Product ID Not Found!")
        return
    if quantity <= 0:
        print("Quantity Must Be Greater Than Zero!")
        return
    if data['stock_quantity'] < quantity:
        print("Insufficient Stock!")
        return
    price = data['price']
    total_amount = price * quantity
    sale_date = input("Enter Sale Date : ")

    query = "insert into sales values (%s,%s,%s,%s,%s,%s)"
    values = sale_id,customer_id,product_id,quantity,total_amount,sale_date

    cursor.execute(query,values)
    conn.commit()
    print("\n Sale Added Successfully")

# ---------- VIEW ALL SALES ----------

def view_all_sales():
    print("-"*36,"VIEW ALL SALES","-"*36)
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select * from sales")
    records = cursor.fetchall()

    print(f"{'Sale ID':<12}{'Customer ID':<18}{'Product ID':<15}{'Quantity':<12}{'Total Amount':<18}{'Sale Date'}")
    print("-"*88)
    for data in records:
        print(f"{data['sale_id']:<12}{data['customer_id']:<18}{data['product_id']:<18}{data['quantity']:<12}{data['total_amount']:<15}{data['sale_date']}")

# ---------- SEARCH SALES BY CUSTOMER ----------

def search_sales_by_customer():
    print("\n---------- SEARCH SALES BY CUSTOMER ----------")
    customer_id = int(input("Enter Customer ID : "))
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select * from sales where customer_id = %s",(customer_id,))
    records = cursor.fetchall()

    if not records:
        print("Product ID Not Found!")
        return

    print("-"*88)
    print(f"{'Sale ID':<12}{'Customer ID':<18}{'Product ID':<15}{'Quantity':<12}{'Total Amount':<18}{'Sale Date'}")
    print("-"*88)
    for data in records:
        print(f"{data['sale_id']:<12}{data['customer_id']:<18}{data['product_id']:<18}{data['quantity']:<12}{data['total_amount']:<15}{data['sale_date']}")

# ---------- CALCULATE TOTAL REVENUE ----------

def calculate_total_revenue():
    print("\n---------- CALCULATE TOTAL REVENUE ----------")
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select sum(total_amount) as total_amount from sales")
    records = cursor.fetchone()
    print(f"Total Sales Revenue : {records['total_amount']}")

# ---------- CALCULATE CUSTOMER PURCHASES ----------

def calculate_customer_purchases():
    print("\n---------- CALCULATE CUSTOMER PURCHASES ----------")
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select customer_id, sum(total_amount) as total_purchase from sales group by customer_id")
    records = cursor.fetchall()

    print(f"{'Customer ID':<25}{'Total Purchases'}")
    print("-"*50)
    for data in records:
        print(f"{data['customer_id']:<28}{data['total_purchase']}")

# ---------- DISPLAY LOW STOCK PRODUCTS ----------

def display_low_stock_products():
    print("-"*36,"DISPLAY LOW STOCK PRODUCTS","-"*36)
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select * from products where stock_quantity <= 10")
    records = cursor.fetchall()

    print(f"{'Products ID':<15}{'Product Name':<18}{'Category':<18}{'Price':<10}{'Stock Quantity':<20}{'Supplier Name'}")
    print("-"*100)
    for data in records:
        print(f"{data['product_id']:<15}{data['product_name']:<18}{data['category']:<18}{data['price']:<15}{data['stock_quantity']:<15}{data['supplier_name']}")

# ---------- CALCULATE TOTAL STOCK VALUE ----------

def calculate_total_stock_value():
    print("\n---------- CALCULATE TOTAL STOCK VALUE ----------")
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select sum(price * stock_quantity) as total_stock_value from products")
    records = cursor.fetchone()

    for result in records.values():
        print(f"Total Inventory Value : {result}")

# ---------- DISPLAY OUT OF STOCK PRODUCTS ----------

def display_out_of_stock_products():
    print("-"*35,"DISPLAY OUT OF STOCK PRODUCTS","-"*35)
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select * from products where stock_quantity = 0")
    records = cursor.fetchall()

    print(f"{'Products ID':<15}{'Product Name':<18}{'Category':<18}{'Price':<10}{'Stock Quantity':<20}{'Supplier Name'}")
    print("-"*101)
    for data in records:
        print(f"{data['product_id']:<15}{data['product_name']:<18}{data['category']:<18}{data['price']:<15}{data['stock_quantity']:<15}{data['supplier_name']}")

# ---------- DISPLAY CATEGORY STOCK SUMMARY ----------

def display_category_stock_summary():
    print("\n---------- DISPLAY CATEGORY STOCK SUMMARY ----------")
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select category, sum(stock_quantity) as total_stock_quantity from products group by category")
    records = cursor.fetchall()

    print(f"{'Category':<32}{'Stock Quantity'}")
    print("-"*52)
    for data in records:
        print(f"{data['category']:<38}{data['total_stock_quantity']}")

# ---------- DISPLAY TOP SELLING PRODUCTS ----------

def display_top_selling_product():
    print("\n---------- DISPLAY TOP SELLING PRODUCTS ----------")
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select product_id, sum(quantity) as total_quantity_sold from sales group by product_id order by total_quantity_sold desc limit 1")
    records = cursor.fetchall()
    
    print(f"{'Product ID':<30}{'Quantity Sold'}")
    print("-"*50)
    for data in records:
        print(f"{data['product_id']:<35}{data['highest_quantity_sold']}")

# ---------- DISPLAY CATEGORY REVENUE ----------

def display_category_revenue():
    print("\n---------- DISPLAY CATEGORY REVENUE ----------")
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    query = '''select p.category, sum(s.total_amount) as total_revenue from products as p 
    inner join sales as s on p.product_id = s.product_id group by p.category'''

    cursor.execute(query)
    records = cursor.fetchall()

    print(f"{'Category':<25}{'Total Revenue'}")
    print("-"*46)
    for data in records:
        print(f"{data['category']:<28}{data['total_revenue']}")

# ---------- DISPLAY MONTHLY REVENUE ----------

def display_monthly_revenue():
    print("-"*12,"DISPLAY MONTHLY REVENUE","-"*12)
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    query = "select year(sale_date) as year, month(sale_date) as month, sum(total_amount) as monthly_revenue " \
    "from sales group by year(sale_date), month(sale_date) order by year, month"
    cursor.execute(query)
    records = cursor.fetchall()

    print(f"{'Year':<15}{'Month':<15}{'Monthly Revenue'}")
    print("-"*49)
    for data in records:
        print(f"{data['year']:<16}{data['month']:<18}{data['monthly_revenue']}")

# ---------- DISPLAY TOP CUSTOMER ----------

def display_top_customer():
    print("-"*19,"DISPLAY TOP CUSTOMER","-"*19)
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    query = '''select c.customer_id, c.customer_name, sum(s.total_amount) as total_purchases from sales as s 
    inner join customers as c on c.customer_id = s.customer_id group by c.customer_id, c.customer_name 
    order by total_purchases desclimit 1'''

    cursor.execute(query)
    records = cursor.fetchall()

    print(f"{'Customer ID':<18}{'Customer Name':<20}{'Total Purchases'}")
    print("-"*60)
    for data in records:
        print(f"{data['customer_id']:<18}{data['customer_name']:<20}{data['total_purchases']}")

# ---------- DISPLAY SALES SUMMARY ----------

def display_sales_summary():
    print("-"*17,"DISPLAY SALES SUMMARY","-"*17)
    conn = get_connector()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("select sum(quantity) as total_sales, sum(total_amount) as revenue, avg(total_amount) as average_sale_amount from sales")
    data = cursor.fetchone()
    print(f"{'Total Sales':<18}{'Revenue':<15}{'Average Sale Amount'}")
    print("-"*57)
    print(f"{data['total_sales']:<18}{data['revenue']:<15}{data['average_sale_amount']}")

# ---------- MAIN MENU ----------

def main_menu():
    while True:
        print("\n========== SUPERMARKET MANAGEMENT SYSTEM ==========")
        print("1. Add Product")
        print("2. Update Product")
        print("3. Delete Product")
        print("4. View All Products")
        print("5. Search Product")
        print("6. View Products by Category")
        print("\n7. Add Customer")
        print("8. Update Customer")
        print("9. Delete Customer")
        print("10. View All Customers")
        print("\n11. Add Sale")
        print("12. View All Sales")
        print("13. Search Sales by Customer")
        print("14. Calculate Total Revenue")
        print("15. Calculate Customer Purchases")
        print("\n16. Display Low Stock Products")
        print("17. Calculate Total Stock Value")
        print("18. Display Out of Stock Products")
        print("19. Category Stock Summary")
        print("\n20. Top Selling Product")
        print("21. Category-wise Revenue")
        print("22. Monthly Revenue")
        print("23. Top Customer")
        print("24. Sales Summary")
        print("\n0. Exit")

        choice = int(input("\nEnter Your Choice : "))

        if choice == 1:
            add_product()
        elif choice == 2:
            update_product()
        elif choice == 3:
            delete_product()
        elif choice == 4:
            view_all_products()
        elif choice == 5:
            search_product()
        elif choice == 6:
            view_products_by_category()
        elif choice == 7:
            add_customer()
        elif choice == 8:
            update_customer()
        elif choice == 9:
            delete_customer()
        elif choice == 10:
            view_all_customers()
        elif choice == 11:
            add_sale()
        elif choice == 12:
            view_all_sales()
        elif choice == 13:
            search_sales_by_customer()
        elif choice == 14:
            calculate_total_revenue()
        elif choice == 15:
            calculate_customer_purchases()
        elif choice == 16:
            display_low_stock_products()
        elif choice == 17:
            calculate_total_stock_value()
        elif choice == 18:
            display_out_of_stock_products()
        elif choice == 19:
            display_category_stock_summary()
        elif choice == 20:
            display_top_selling_product()
        elif choice == 21:
            display_category_revenue()
        elif choice == 22:
            display_monthly_revenue()
        elif choice == 23:
            display_top_customer()
        elif choice == 24:
            display_sales_summary()
        elif choice == 0:
            print("Thank you for using Supermarket Management System")
            break
        else:
            print("Invalid Choice! Please Enter Choice Between 0 and 24")

main_menu()
