from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def hello_world():
    return render_template("index.html", title="COCAINA")

@app.route("/fibo")
def test_page():
    fibo_int = request.args.get("fibonacci", "12")
    fibo_num = fibonacci(int(fibo_int))  

    return render_template(
        "fibo.html", 
        fibonacci=fibo_int,  
        fibo_num=fibo_num, 
        title="Fibonacci"
    )

def fibonacci(fibo_num):
    if fibo_num == 0:
        return 0
    elif fibo_num == 1:
        return 1
    
    return fibonacci(fibo_num - 1) + fibonacci(fibo_num - 2)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)