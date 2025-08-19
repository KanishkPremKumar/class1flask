from flask import Flask, render_template, request
from datetime import datetime
app=Flask(__name__)
@app.route("/", methods=["GET", "POST"])
def index():
    age= None
    error_message=None
    try:
        if request.method=="POST":
            date_of_birth=request.form["dob"]
            dob=datetime.strptime(date_of_birth, "%Y-%m-%d")
            today=datetime.today()
            age=today.year-dob.year-((today.month, today.day))
    except Exception as e:
        error_message=f"Error calculating age: {e}"
    return render_template("index.html", age=age, error_message=error_message)
if __name__== "__main__":
    app.run(debug=True)