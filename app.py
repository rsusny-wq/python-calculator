from flask import Flask, render_template, request
from calc_logic import add, subtract, multiply, divide

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    if request.method == 'POST':
        try:
            a = float(request.form.get('a', ''))
            b = float(request.form.get('b', ''))
            op = request.form.get('op')
            if op == '+':
                result = add(a, b)
            elif op == '-':
                result = subtract(a, b)
            elif op == '*':
                result = multiply(a, b)
            elif op == '/':
                result = divide(a, b)
                if isinstance(result, str):  # division error message
                    error = result
                    result = None
            else:
                error = 'Unsupported operator.'
        except ValueError:
            error = 'Invalid numeric input.'
        except Exception as e:
            error = str(e)
    return render_template('index.html', result=result, error=error)

if __name__ == '__main__':
    # Enable debug mode for development
    app.run(debug=True)

# Expose app for Vercel
app = app

