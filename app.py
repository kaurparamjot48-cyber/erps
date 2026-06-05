from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "erp_secret_key"


# DATABASE CONNECTION
def get_db_connection():
    conn = sqlite3.connect("erp.db")
    conn.row_factory = sqlite3.Row
    return conn


# LOGIN
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:
            session["user"] = username
            return redirect("/dashboard")

        return "Invalid Username or Password"

    return render_template("login.html")


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    conn = get_db_connection()
    cursor = conn.cursor()

    # Employee Count
    cursor.execute("SELECT COUNT(*) FROM employees")
    employee_count = cursor.fetchone()[0]

    # Product Count
    cursor.execute("SELECT COUNT(*) FROM products")
    product_count = cursor.fetchone()[0]

    # Sales Count
    cursor.execute("SELECT COUNT(*) FROM sales")
    sales_count = cursor.fetchone()[0]

    # Revenue
    cursor.execute("SELECT SUM(total_amount) FROM sales")
    revenue = cursor.fetchone()[0]

    if revenue is None:
        revenue = 0

    conn.close()

    return render_template(
        "dashboard.html",
        employee_count=employee_count,
        product_count=product_count,
        sales_count=sales_count,
        revenue=revenue
    )


# LOGOUT
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")


# EMPLOYEES
@app.route("/employees", methods=["GET", "POST"])
def employees():

    if "user" not in session:
        return redirect("/")

    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        department = request.form["department"]

        cursor.execute("""
            INSERT INTO employees
            (name, email, phone, department)
            VALUES (?, ?, ?, ?)
        """, (name, email, phone, department))

        conn.commit()

    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()

    conn.close()

    return render_template(
        "employees.html",
        employees=employees
    )


# DELETE EMPLOYEE
@app.route("/delete_employee/<int:id>")
def delete_employee(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM employees WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/employees")


# EDIT EMPLOYEE
@app.route("/edit_employee/<int:id>", methods=["GET", "POST"])
def edit_employee(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        department = request.form["department"]

        cursor.execute("""
            UPDATE employees
            SET name=?,
                email=?,
                phone=?,
                department=?
            WHERE id=?
        """, (
            name,
            email,
            phone,
            department,
            id
        ))

        conn.commit()
        conn.close()

        return redirect("/employees")

    cursor.execute(
        "SELECT * FROM employees WHERE id=?",
        (id,)
    )

    employee = cursor.fetchone()

    conn.close()

    return render_template(
        "edit_employee.html",
        employee=employee
    )


# PRODUCTS
@app.route("/products", methods=["GET", "POST"])
def products():

    if "user" not in session:
        return redirect("/")

    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":

        product_name = request.form["product_name"]
        category = request.form["category"]
        quantity = request.form["quantity"]
        price = request.form["price"]

        cursor.execute("""
            INSERT INTO products
            (product_name, category, quantity, price)
            VALUES (?, ?, ?, ?)
        """, (
            product_name,
            category,
            quantity,
            price
        ))

        conn.commit()

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    conn.close()

    return render_template(
        "products.html",
        products=products
    )


# DELETE PRODUCT
@app.route("/delete_product/<int:id>")
def delete_product(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM products WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/products")


# EDIT PRODUCT
@app.route("/edit_product/<int:id>", methods=["GET", "POST"])
def edit_product(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":

        product_name = request.form["product_name"]
        category = request.form["category"]
        quantity = request.form["quantity"]
        price = request.form["price"]

        cursor.execute("""
            UPDATE products
            SET product_name=?,
                category=?,
                quantity=?,
                price=?
            WHERE id=?
        """, (
            product_name,
            category,
            quantity,
            price,
            id
        ))

        conn.commit()
        conn.close()

        return redirect("/products")

    cursor.execute(
        "SELECT * FROM products WHERE id=?",
        (id,)
    )

    product = cursor.fetchone()

    conn.close()

    return render_template(
        "edit_product.html",
        product=product
    )


# SALES
@app.route("/sales", methods=["GET", "POST"])
def sales():

    if "user" not in session:
        return redirect("/")

    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":

        customer_name = request.form["customer_name"]
        product_name = request.form["product_name"]
        quantity = request.form["quantity"]
        total_amount = request.form["total_amount"]

        cursor.execute("""
            INSERT INTO sales
            (customer_name, product_name, quantity, total_amount)
            VALUES (?, ?, ?, ?)
        """, (
            customer_name,
            product_name,
            quantity,
            total_amount
        ))

        conn.commit()

    cursor.execute("SELECT * FROM sales")
    sales = cursor.fetchall()

    conn.close()

    return render_template(
        "sales.html",
        sales=sales
    )


# DELETE SALE
@app.route("/delete_sale/<int:id>")
def delete_sale(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM sales WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/sales")


if __name__ == "__main__":
    app.run(debug=True)