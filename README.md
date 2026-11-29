# 📦 Django Order Management System

A web-based Order Management System built with Django, Python, HTML, CSS, JavaScript and SQLite. This application allows users to register, sign in, create and manage customer orders, calculate prices, apply discounts and track order statuses.

## 🚀 Features

- **User Authentication** – Secure registration, login and logout.
- **Order Management** – Create, view, update and delete orders.
- **Automatic Calculations** – Calculate order subtotal based on quantity and unit price.
- **Discount System** – Apply percentage discounts and calculate discount amounts.
- **Final Total** – Automatically calculate the final price after discount.
- **Order Status Management** – Manage Pending, Processing, Completed and Cancelled orders.
- **Dashboard** – View orders and total order values.
- **Toast Notifications** – Success and error messages.
- **SQLite Database** – Store users and orders.
- **Responsive UI** – HTML and CSS interface.

## 🛠️ Technologies Used

| Technology | Description |
|---|---|
| Python | Backend programming language |
| Django | Web framework |
| HTML5 | Web page structure |
| CSS3 | Styling |
| JavaScript | Live calculations |
| SQLite | Database |

## 📊 Order Calculation

The system automatically calculates order prices.

**Subtotal:**

`Quantity × Unit Price`

**Discount Amount:**

`Subtotal × Discount Percentage ÷ 100`

**Final Total:**

`Subtotal − Discount Amount`

### Example

| Item | Value |
|---|---:|
| Product | Laptop |
| Quantity | 4 |
| Unit Price | $500 |
| Subtotal | $2,000 |
| Discount | 10% |
| Discount Amount | $200 |
| **Final Total** | **$1,800** |

## 📁 Project Structure

```text
order_management/
│
├── manage.py
├── db.sqlite3
├── requirements.txt
│
├── order_management/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── orders/
    ├── models.py
    ├── views.py
    ├── forms.py
    ├── urls.py
    ├── migrations/
    ├── templates/
    │   └── orders/
    └── static/
        └── orders/
            └── style.css
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/awo211/Order-Managments-.git
```

### 2. Navigate to the project folder

```bash
cd Order-Managments-
```

If the `manage.py` file is inside a nested folder, enter that folder before running Django commands.

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Create database migrations

```bash
py manage.py makemigrations
```

### 5. Apply migrations

```bash
py manage.py migrate
```

### 6. Start the development server

```bash
py manage.py runserver
```

### 7. Open the application

Visit:

http://127.0.0.1:8000/

## 🔐 Authentication

Users can:

- Create a new account.
- Log in.
- Log out.
- Access order management pages after authentication.

## 📦 Order Statuses

- Pending
- Processing
- Completed
- Cancelled

## 🔮 Future Improvements

- PDF invoice generation.
- Sales reports and analytics.
- Product inventory management.
- Payment tracking.
- Tax calculation.
- Export orders to Excel.
- Search and filtering.

## 👨‍💻 Author

**Awo Muse**

GitHub: [@awo211](https://github.com/awo211)

## 📄 License

This project was developed for learning and educational purposes.

---

⭐ If you find this project useful, feel free to fork it and improve it.
