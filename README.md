# 🎟️ Coupons Hub

### 💰 Discover Deals. Save More. Manage Coupons Easily.

**Coupons Hub** is a web-based coupon management application developed using Python, FastAPI, and MySQL. It provides a centralized platform where users can explore discount coupons, browse stores and categories, and find available offers. It also provides an admin dashboard to manage coupons, stores, categories, and coupon activities efficiently.

---

## 📌 Project Overview

The main purpose of Coupons Hub is to make coupon management simple, organized, and accessible. Users can browse available coupons, view coupon details, discover discounts, and access store websites.

Administrators can manage coupon information, verify coupons, update existing records, and monitor coupon activities through an easy-to-use dashboard.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | Backend web framework |
| MySQL | Database management |
| SQLAlchemy | ORM for database operations |
| PyMySQL | MySQL database connectivity |
| HTML | Web page structure |
| CSS | Styling and responsive design |
| JavaScript | Frontend interactivity |
| Jinja2 | Dynamic HTML templating |

---

## ✨ Features

### 🏠 1. Home Page
- Attractive homepage with project introduction.
- Display total number of coupons.
- Show verified coupon count.
- Display recent coupon activities.
- View the latest added coupons.

### 🎫 2. Coupon Management
- Add new coupons with complete information.
- View all available coupons.
- Update existing coupon details.
- Delete coupon records.
- View individual coupon details.
- Store coupon title, store name, category, discount, and coupon code.
- Add coupon descriptions and store website URLs.
- Maintain coupon expiry dates.
- Verify coupons.
- Track coupon usage and copy counts.

### 🔍 3. Search and Browse Coupons
- Browse available coupons.
- Search for coupons by relevant information.
- Explore coupons based on categories.
- View coupon details and discount information.
- Copy coupon codes.
- Visit the respective store website through the provided link.

### 🏷️ 4. Category Management
- Organize coupons into different categories.
- Browse coupons by category.
- View category-wise coupon information.

**Available Categories:**
- Fashion
- Electronics
- Food
- Travel
- Beauty
- Shopping

### 🏪 5. Store Management
- View available stores.
- Explore coupons associated with different stores.
- Access store websites.
- Organize coupon information based on stores.

### ⚙️ 6. Admin Dashboard
- View overall coupon statistics.
- Manage coupon records.
- Add new coupons.
- Update coupon information.
- Delete coupons.
- Verify coupon details.
- Monitor coupon activities.
- Track coupon usage information.

### 📊 7. Activity Tracking
- Record coupon-related activities.
- Store activity names and descriptions.
- Maintain activity dates.
- Display recent activities on the dashboard.

---

## 🗄️ Database

**Database Name:** `coupons_hub`

The application uses MySQL to store and manage coupon information.

Database operations are handled using SQLAlchemy and PyMySQL.

**Main Database Tables:**
- `coupons` – Stores coupon details, discount information, expiry dates, verification status, and usage counts.
- `activities` – Stores coupon-related activity information.

---

## 📂 Project Structure

```text
Coupons_Hub/
│
├── main.py
├── models.py
├── database.py
├── requirements.txt
├── .gitignore
│
└── templates/
    ├── base.html
    ├── home.html
    ├── coupons.html
    ├── add_coupon.html
    ├── update_coupon.html
    ├── coupon_details.html
    ├── categories.html
    ├── stores.html
    └── admin.html
```

---

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/likhithanagadivya/Coupons_Hub.git
```

### 2. Navigate to the Project Folder

```bash
cd Coupons_Hub
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 4. Activate the Virtual Environment

```bash
source venv/bin/activate
```

### 5. Install Required Packages

```bash
pip install -r requirements.txt
```

### 6. Configure the MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE coupons_hub;
```

Configure your MySQL database connection in `database.py` using your local MySQL credentials.

### 7. Run the Application

```bash
uvicorn main:app --reload
```

### 8. Open the Application

Visit the following URL in your browser:

```text
http://127.0.0.1:8000
```

---

## 📖 API Documentation

FastAPI provides interactive API documentation.

After starting the application, visit:

**Swagger UI:**
```text
http://127.0.0.1:8000/docs
```

**ReDoc:**
```text
http://127.0.0.1:8000/redoc
```

---

## 🎯 Project Objective

The objective of Coupons Hub is to develop a user-friendly coupon management platform that simplifies coupon discovery, organization, and administration. It combines a FastAPI backend with a MySQL database and an interactive web interface to provide an efficient coupon management experience.

---

## 👩‍💻 Developed By

**Likhitha Naga Divya**

**GitHub:** [likhithanagadivya](https://github.com/likhithanagadivya)

---

### ❤️ Developed with Python, FastAPI, and MySQL
