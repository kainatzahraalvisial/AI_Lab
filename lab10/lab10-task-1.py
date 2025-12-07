from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculator():
    if request.method == 'POST':
        num1 = int(request.form['num1'])
        num2 = int(request.form['num2'])
        operation = request.form['operation']

        if operation == 'add':
            result = num1 + num2
            op_symbol = '+'
        elif operation == 'subtract':
            result = num1 - num2
            op_symbol = '-'
        elif operation == 'multiply':
            result = num1 * num2
            op_symbol = '*'
        elif operation == 'divide':
            if num2 != 0:
                result = num1 / num2
                op_symbol = '/'
            else:
                return render_template('results.html', error="Division by zero is not allowed")

        return render_template('results.html', result=result, num1=num1, num2=num2, operation=op_symbol)

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
