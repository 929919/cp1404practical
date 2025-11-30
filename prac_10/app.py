from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return "<h1>Hello World :) - That's my app</h1>"

@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f"Hello {name}"

# Função de conversão de Celsius para Fahrenheit
def celsius_to_fahrenheit(c):
    return c * 9/5 + 32

@app.route('/temp/<celsius>')
def show_temp(celsius):
    f = celsius_to_fahrenheit(float(celsius))
    return f"{celsius}°C is {f:.2f}°F"

if __name__ == "__main__":
    app.run(debug=True)
