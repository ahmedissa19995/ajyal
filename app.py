from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# قراءة الملف من الصف الثاني (header=1) لتعيين الأعمدة تلقائيًا
df = pd.read_excel("sales.xlsx", sheet_name="مدخلات", header=1, usecols="B:L")

# تنظيف أسماء الأعمدة
df.columns = df.columns.str.strip()
df.columns = df.columns.str.replace("\u200e", "")
df.columns = df.columns.str.replace("\u200f", "")
df.columns = df.columns.str.replace("\n", "")

# تحويل أكواد العملاء وأكواد الأصناف إلى string بدون .0
df["كود العميل"] = df["كود العميل"].apply(lambda x: str(int(x)).strip() if pd.notnull(x) else "")
df["كود الصنف"] = df["كود الصنف"].apply(lambda x: str(int(x)).strip() if pd.notnull(x) else "")

@app.route("/", methods=["GET", "POST"])
def search():
    filtered = pd.DataFrame()
    client_code = ""
    product_code = ""

    if request.method == "POST":
        client_code = request.form.get("search_client", "").strip()
        product_code = request.form.get("search_product", "").strip()

        if client_code:
            filtered = df[df["كود العميل"] == client_code]

            if product_code:
                filtered = filtered[filtered["كود الصنف"] == product_code]

    records = filtered.to_dict(orient="records")
    columns = df.columns.tolist()

    return render_template(
        "search.html",
        data=records,
        columns=columns,
        search_client=client_code,
        search_product=product_code
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)