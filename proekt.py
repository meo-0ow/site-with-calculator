# ТОЧНО ЭТО ДОЛЖНО БЫТЬ В proekt.py (без <!DOCTYPE html> и т.д. в начале!)
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculator():
    result = None
    if request.method == "POST":
        try:
            # Получаем данные и сразу переводим в числа
            n1 = float(request.form.get("num1", 0))
            n2 = float(request.form.get("num2", 0))
            op = request.form.get("operation")

            if op == "+": result = n1 + n2
            elif op == "-": result = n1 - n2
            elif op == "*": result = n1 * n2
            elif op == "/":
                result = n1 / n2 if n2 != 0 else "Ошибка: деление на 0"
        except Exception:
            result = "Ошибка ввода"

    return render_template("calculator.html", result=result)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=8080)

