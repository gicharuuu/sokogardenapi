from flask import * 


# initialize the flask app
app=Flask(__name__)

#Create route
@app.route("/api/home")
def home():
    return jsonify({"Message":"Welcome to Home Api"})


# create the product route
@app.route("/api/product")
def product():
    return jsonify({"Message":"Welcome to product api"})

@app.route("/api/services")
def services():
    return jsonify({"Message":"Welcome to our services API"})

# a route for adding 2 numbers
@app.route("/api/calc",methods=["POST"])
def calc():
    # request the data 
    num1=request.form["num1"]
    num2=request.form["num2"]
    sum=int(num1)+int(num2)
    return jsonify({"Answer":sum})

@app.route("/api/multiply",methods=["POST"])
def multiply():
    num1=request.form["num1"]
    num2=request.form["num2"]
    answer=int(num1)*int(num2)
    return jsonify({"Answer":answer})

app.run(debug=True)
