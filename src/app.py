
from flask import Flask, render_template, request
from database import connect_db
import pandas as pd

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)


@app.route("/")
def home():

    db = connect_db()
    cursor = db.cursor()

    # Get total sales from MySQL
    cursor.execute("SELECT SUM(sales) FROM sales")
    total_sales = cursor.fetchone()[0]

    # Get best-selling product family
    cursor.execute("""
        SELECT family
        FROM sales
        GROUP BY family
        ORDER BY SUM(sales) DESC
        LIMIT 1
    """)
    top_product = cursor.fetchone()[0]

    # Get best-performing store
    cursor.execute("""
        SELECT store_nbr
        FROM sales
        GROUP BY store_nbr
        ORDER BY SUM(sales) DESC
        LIMIT 1
    """)
    top_store = cursor.fetchone()[0]

    # Get sales totals for all product families
    cursor.execute("""
    SELECT family, SUM(sales) AS total_sales
    FROM sales
    GROUP BY family
    ORDER BY total_sales DESC
    """)

    family_sales = cursor.fetchall()

    cursor.close()
    db.close()

    # Read the existing forecast file
    forecast_df = pd.read_csv("sales_forecast.csv")
    forecast_data = forecast_df.to_dict(orient="records")

    return render_template(
        "index.html",
        total_sales=f"{total_sales:,.2f}",
        top_product=top_product,
        top_store=top_store,
        forecast_data=forecast_data,
        family_sales=family_sales
    )

@app.route("/search")
def search():

    store_nbr = request.args.get("store_nbr")
    family = request.args.get("family")

    db = connect_db()
    cursor = db.cursor()

    query = """
        SELECT sale_date, store_nbr, family, sales
        FROM sales
        WHERE 1=1
    """

    values = []

    if store_nbr:
        query += " AND store_nbr = %s"
        values.append(int(store_nbr))

    if family:
        query += " AND family LIKE %s"
        values.append("%" + family + "%")

    query += " LIMIT 100"

    cursor.execute(query, values)
    results = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("search.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)
