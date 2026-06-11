# from fastapi import FastAPI
# import mysql.connector

# app = FastAPI()


# # Create fresh DB connection every time
# def get_connection():
#     return mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="actowiz",
#         database="bonker_lulu_only"
#     )


# # GET ALL PRODUCTS
# @app.get("/products")
# def fetch_all_products():
#     conn = get_connection()
#     cur = conn.cursor(dictionary=True)

#     try:
#         cur.execute("SELECT * FROM bonker_products")
#         result = cur.fetchall()
#         return result

#     except Exception as e:
#         return {"error": str(e)}

#     finally:
#         cur.close()
#         conn.close()


# # GET PRODUCT BY ID
# @app.get("/products/{product_id}")
# def fetch_product(product_id: int):
#     conn = get_connection()
#     cur = conn.cursor(dictionary=True)

#     try:
#         cur.execute(
#             "SELECT * FROM bonker_products WHERE id = %s",
#             (product_id,)
#         )
#         result = cur.fetchone()

#         if result:
#             return result

#         return {"message": "Product not found"}

#     except Exception as e:
#         return {"error": str(e)}

#     finally:
#         cur.close()
#         conn.close()


# @app.get("/")
# def home():
#     return {"message": "Bonker Product API"}

from fastapi import FastAPI, Query, Request
import mysql.connector
from pydantic import BaseModel

class Book(BaseModel):
    title: str
    product_url: str
    price: str
    stock: str
    imageUrl: str


def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="fast_api"
    )

app = FastAPI()

@app.get("/products/")
def fetch_products(ids: str = Query(...)):  # REQUIRED parameter

    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    try:
        # split and clean input safely
        id_list = []

        for i in ids.split(","):
            i = i.strip()

            if not i.isdigit():
                return {"error": f"Invalid id: {i}"}

            id_list.append(int(i))

        query = "SELECT * FROM dealers WHERE id IN (%s)" % (
            ",".join(["%s"] * len(id_list))
        )

        cur.execute(query, tuple(id_list))
        return cur.fetchall()

    except Exception as e:
        return {"error": str(e)}

    finally:
        cur.close()
        conn.close()



@app.post("/import-dealers/")
def import_dealers(book: Book):
    print(book)
    conn = get_connection()
    cur = conn.cursor()

    try:
        query = """
        INSERT INTO dealers
        (title,product_url,price,stock,image_Url)
        VALUES (%s, %s, %s, %s, %s)
        """

        cur.execute(query, (book.title,book.product_url,book.price,book.stock,book.imageUrl))

        print(cur)

    except Exception as e:
        conn.rollback()
        return {"error": str(e)}

    finally:
        conn.commit()
        cur.close()
        conn.close()