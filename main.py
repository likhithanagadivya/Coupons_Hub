
from fastapi import FastAPI, Form, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from pydantic import ValidationError
from datetime import date
import sqlite3

from database import get_connection
from models import Coupon


app = FastAPI()

templates = Jinja2Templates(directory="templates")


# ACTIVITY FUNCTION
def add_activity(activity_name, description):

    connection = get_connection()
    cursor = connection.cursor()

    q = """
    INSERT INTO activities(activity_name, description)
    VALUES (?, ?)
    """

    cursor.execute(q, (activity_name, description))

    connection.commit()
    connection.close()


# 1. HOME PAGE
@app.get("/")
def home(req: Request):

    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    q1 = "SELECT COUNT(*) FROM coupons"
    cursor.execute(q1)
    total_coupons = cursor.fetchone()[0]

    q2 = """
    SELECT COUNT(*) FROM coupons
    WHERE is_verified = 1
    """
    cursor.execute(q2)
    total_verified = cursor.fetchone()[0]

    q3 = """
    SELECT * FROM coupons
    ORDER BY coupon_id DESC
    LIMIT 5
    """
    cursor.execute(q3)
    latest_coupons = cursor.fetchall()

    q4 = """
    SELECT * FROM activities
    ORDER BY activity_id DESC
    LIMIT 5
    """
    cursor.execute(q4)
    activities = cursor.fetchall()

    connection.close()

    return templates.TemplateResponse(
        request=req,
        name="home.html",
        context={
            "total_coupons": total_coupons,
            "total_verified": total_verified,
            "latest_coupons": latest_coupons,
            "activities": activities
        }
    )


# 2. VIEW ALL COUPONS
@app.get("/coupons")
def view_coupons(req: Request, search: str = ""):

    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    q = """
    SELECT * FROM coupons
    WHERE title LIKE ? OR store_name LIKE ?
    ORDER BY coupon_id DESC
    """

    search_value = f"%{search}%"

    cursor.execute(q, (search_value, search_value))

    coupons = cursor.fetchall()

    connection.close()

    return templates.TemplateResponse(
        request=req,
        name="coupons.html",
        context={
            "coupons": coupons,
            "search": search
        }
    )


# 3. ADD COUPON FORM
@app.get("/coupons/add")
def send_coupon_form(req: Request):

    return templates.TemplateResponse(
        request=req,
        name="add_coupon.html",
        context={}
    )



# 4. CREATE COUPON
@app.post("/coupons/add")
def create_coupon(
    title: str = Form(),
    store_name: str = Form(),
    category: str = Form(),
    coupon_code: str = Form(),
    discount: str = Form(),
    description: str = Form(),
    store_url: str = Form(),
    expiry_date: date = Form(),
    is_verified: int = Form(default=0)
):

    try:

        coupon = Coupon(
            title=title,
            store_name=store_name,
            category=category,
            coupon_code=coupon_code,
            discount=discount,
            description=description,
            store_url=store_url,
            expiry_date=expiry_date,
            is_verified=is_verified
        )

    except ValidationError:

        return RedirectResponse(
            url="/coupons/add",
            status_code=303
        )

    connection = get_connection()
    cursor = connection.cursor()

    # INSERT COUPON
    q = """
    INSERT INTO coupons(
        title, store_name, category, coupon_code,
        discount, description, store_url,
        expiry_date, is_verified
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """

    values = (
        coupon.title,
        coupon.store_name,
        coupon.category,
        coupon.coupon_code,
        coupon.discount,
        coupon.description,
        coupon.store_url,
        coupon.expiry_date.isoformat(),
        coupon.is_verified
    )

    cursor.execute(q, values)

    # INSERT STORE AUTOMATICALLY
    q2 = """
    INSERT OR IGNORE INTO stores(store_name, store_url)
    VALUES (?, ?)
    """

    cursor.execute(
        q2,
        (coupon.store_name, coupon.store_url)
    )

    # INSERT CATEGORY AUTOMATICALLY
    q3 = """
    INSERT OR IGNORE INTO categories(category_name)
    VALUES (?)
    """

    cursor.execute(
        q3,
        (coupon.category,)
    )

    connection.commit()
    connection.close()

    # SAVE ACTIVITY
    add_activity(
        "Coupon Added",
        f"{coupon.title} coupon was added"
    )

    return RedirectResponse(
        url="/coupons",
        status_code=303
    )



# 5. COUPON DETAILS
@app.get("/coupons/{coupon_id}")
def coupon_details(req: Request, coupon_id: int):

    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    q = """
    SELECT * FROM coupons
    WHERE coupon_id = ?
    """

    cursor.execute(q, (coupon_id,))

    coupon = cursor.fetchone()

    connection.close()

    if coupon is None:
        return RedirectResponse(
            url="/coupons",
            status_code=303
        )

    return templates.TemplateResponse(
        request=req,
        name="coupon_details.html",
        context={"coupon": coupon}
    )


# 6. DELETE COUPON
@app.post("/coupons/delete/{coupon_id}")
def delete_coupon(coupon_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    q = """
    DELETE FROM coupons
    WHERE coupon_id = ?
    """

    cursor.execute(q, (coupon_id,))

    connection.commit()
    connection.close()

    add_activity(
        "Coupon Deleted",
        f"Coupon ID {coupon_id} was deleted"
    )

    return RedirectResponse(
        url="/coupons",
        status_code=303
    )


# 7. UPDATE COUPON FORM
@app.get("/coupons/update/{coupon_id}")
def update_coupon_form(req: Request, coupon_id: int):

    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    q = """
    SELECT * FROM coupons
    WHERE coupon_id = ?
    """

    cursor.execute(q, (coupon_id,))

    coupon = cursor.fetchone()

    connection.close()

    if coupon is None:
        return RedirectResponse(
            url="/coupons",
            status_code=303
        )

    return templates.TemplateResponse(
        request=req,
        name="update_coupon.html",
        context={"coupon": coupon}
    )


# 8. UPDATE COUPON
@app.post("/coupons/update/{coupon_id}")
def update_coupon(
    coupon_id: int,
    title: str = Form(),
    store_name: str = Form(),
    category: str = Form(),
    coupon_code: str = Form(),
    discount: str = Form(),
    description: str = Form(),
    store_url: str = Form(),
    expiry_date: date = Form(),
    is_verified: int = Form(default=0)
):

    try:

        coupon = Coupon(
            title=title,
            store_name=store_name,
            category=category,
            coupon_code=coupon_code,
            discount=discount,
            description=description,
            store_url=store_url,
            expiry_date=expiry_date,
            is_verified=is_verified
        )

    except ValidationError:

        return RedirectResponse(
            url=f"/coupons/update/{coupon_id}",
            status_code=303
        )

    values = (
        coupon.title,
        coupon.store_name,
        coupon.category,
        coupon.coupon_code,
        coupon.discount,
        coupon.description,
        coupon.store_url,
        coupon.expiry_date.isoformat(),
        coupon.is_verified,
        coupon_id
    )

    connection = get_connection()
    cursor = connection.cursor()

    q = """
    UPDATE coupons
    SET
        title = ?,
        store_name = ?,
        category = ?,
        coupon_code = ?,
        discount = ?,
        description = ?,
        store_url = ?,
        expiry_date = ?,
        is_verified = ?
    WHERE coupon_id = ?
    """

    cursor.execute(q, values)

    connection.commit()
    connection.close()

    add_activity(
        "Coupon Updated",
        f"{title} coupon was updated"
    )

    return RedirectResponse(
        url="/coupons",
        status_code=303
    )


# 9. VERIFY COUPON
@app.post("/coupons/verify/{coupon_id}")
def verify_coupon(coupon_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    q = """
    UPDATE coupons
    SET is_verified = 1
    WHERE coupon_id = ?
    """

    cursor.execute(q, (coupon_id,))

    connection.commit()
    connection.close()

    add_activity(
        "Coupon Verified",
        f"Coupon ID {coupon_id} was verified"
    )

    return RedirectResponse(
        url="/admin",
        status_code=303
    )


# 10. COPY COUPON
@app.post("/coupons/copy/{coupon_id}")
def copy_coupon(coupon_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    q = """
    UPDATE coupons
    SET copy_count = copy_count + 1
    WHERE coupon_id = ?
    """

    cursor.execute(q, (coupon_id,))

    connection.commit()
    connection.close()

    return RedirectResponse(
        url=f"/coupons/{coupon_id}",
        status_code=303
    )


# 11. ADMIN DASHBOARD
@app.get("/admin")
def admin_dashboard(req: Request):

    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    q1 = "SELECT COUNT(*) FROM coupons"
    cursor.execute(q1)
    total_coupons = cursor.fetchone()[0]

    q2 = """
    SELECT COUNT(*) FROM coupons
    WHERE is_verified = 1
    """
    cursor.execute(q2)
    verified_coupons = cursor.fetchone()[0]

    q3 = """
    SELECT COUNT(*) FROM coupons
    WHERE expiry_date < date('now')
    """
    cursor.execute(q3)
    expired_coupons = cursor.fetchone()[0]

    q4 = """
    SELECT * FROM coupons
    ORDER BY coupon_id DESC
    """
    cursor.execute(q4)
    coupons = cursor.fetchall()

    connection.close()

    return templates.TemplateResponse(
        request=req,
        name="admin.html",
        context={
            "total_coupons": total_coupons,
            "verified_coupons": verified_coupons,
            "expired_coupons": expired_coupons,
            "coupons": coupons
        }
    )


# 12. VIEW STORES
@app.get("/stores")
def view_stores(req: Request):

    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    q = """
    SELECT * FROM stores
    ORDER BY store_id DESC
    """

    cursor.execute(q)

    stores = cursor.fetchall()

    connection.close()

    return templates.TemplateResponse(
        request=req,
        name="stores.html",
        context={"stores": stores}
    )


# 13. VIEW CATEGORIES
@app.get("/categories")
def view_categories(req: Request):

    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    q = """
    SELECT * FROM categories
    ORDER BY category_id DESC
    """

    cursor.execute(q)

    categories = cursor.fetchall()

    connection.close()

    return templates.TemplateResponse(
        request=req,
        name="categories.html",
        context={"categories": categories}
    )
