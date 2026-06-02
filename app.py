# from flask import Flask, render_template, request, redirect, url_for
# from tracker import ExpenseTracker
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from tracker import ExpenseTracker



app = Flask(__name__)
app.secret_key = "expense_secret_key"

tracker = ExpenseTracker()
tracker.init_db()


# @app.route("/")
# def index():

#     page = request.args.get("page", 1, type=int)

#     per_page = 10

#     expenses = tracker.get_expenses(page, per_page)

#     total_expenses = tracker.count_expenses()

#     total_pages = (total_expenses + per_page - 1) // per_page

#     total = tracker.total()

#     return render_template(
#         "index.html",
#         expenses=expenses,
#         total=total,
#         page=page,
#         total_pages=total_pages
#     )


# @app.route("/add", methods=["GET", "POST"])
# def add():

#     if request.method == "POST":
#         date = request.form["date"]
#         description = request.form["description"]
#         amount = request.form["amount"]

#         tracker.add_expense(date, description, amount)

#         return redirect(url_for("index"))

#     return render_template("add.html")

@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        date = request.form["date"]
        description = request.form["description"]
        amount = request.form["amount"]

        # tracker.add_expense(
        #     date,
        #     description,
        #     amount
        # )
        
        tracker.add_expense(
        date,
        description,
        amount
        )

        flash(
        "Expense added successfully!",
        "success"
        )

        return redirect(url_for("index"))

    page = request.args.get("page", 1, type=int)

    per_page = 10

    expenses = tracker.get_expenses(page, per_page)

    total_expenses = tracker.count_expenses()

    total_pages = (total_expenses + per_page - 1) // per_page

    total = tracker.total()

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        page=page,
        total_pages=total_pages
    )

# @app.route("/edit/<int:id>", methods=["GET", "POST"])
# def edit(id):

#     if request.method == "POST":

#         date = request.form["date"]
#         description = request.form["description"]
#         amount = request.form["amount"]

#         tracker.update_expense(
#             id,
#             date,
#             description,
#             amount
#         )

#         return redirect(url_for("index"))

#     expense = tracker.get_expense(id)

#     return render_template(
#         "edit.html",
#         expense=expense
#     )


@app.route("/update/<int:id>", methods=["POST"])
def update(id):

    date = request.form["date"]
    description = request.form["description"]
    amount = request.form["amount"]

    tracker.update_expense(
        id,
        date,
        description,
        amount
    )

    return redirect(url_for("index"))


@app.route("/delete/<int:id>")
def delete(id):

    tracker.delete_expense(id)

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)

