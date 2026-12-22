from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sympy as sp
from pathlib import Path

# React puts its assets under static/ inside the build directory.
build_dir = Path(__file__).resolve().parent / 'static'
app = Flask(__name__, static_folder=None)
CORS(app)


@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def serve(path):
    if not path or (not Path(path).suffix and not path.startswith('static/')):
        path = 'index.html'
    return send_from_directory(build_dir, path)


@app.route('/compute', methods=['POST'])
def compute():
    data = request.get_json()
    expr_input = data.get('expression', '').replace('^', '**').strip()
    parts = data.get('operation', '').split()
    operation_input = parts[0].lower() if parts else ''
    
    try:
        expr = sp.sympify(expr_input)
        symbols = expr.free_symbols
    except sp.SympifyError:
        return jsonify({'error': 'Invalid function input.'}), 400

    default_var = next(iter(symbols)) if len(symbols) == 1 else sp.Symbol('x')

    if operation_input == 'parder':
        if len(parts) != 2:
            return jsonify({'error': "Invalid partial derivative command. Use 'parder <variable>'."}), 400
        var_str = parts[1]
        var = sp.Symbol(var_str)
        if var not in symbols:
            return jsonify({'error': f"Variable '{var}' not found in the expression."}), 400
        result = sp.diff(expr, var)
        operation_name = f"Partial Derivative with respect to {var}"
    elif operation_input == 'der' and len(parts) == 1:
        result = sp.diff(expr, default_var)
        operation_name = "Derivative"
    elif operation_input == 'int' and len(parts) == 1:
        result = sp.integrate(expr, default_var)
        operation_name = "Integral"
    else:
        return jsonify({'error': "Invalid operation. Please enter 'der' for derivative, 'int' for integral, or 'parder <variable>' for partial derivative."}), 400

    simplified_result = sp.simplify(result)
    result_latex = sp.latex(simplified_result)
    operation_latex = sp.latex(operation_name)
    expr_latex = sp.latex(expr)

    response = {
        'operation': operation_name,
        'expression': expr_input.replace('**', '^'),
        'result': str(simplified_result),
        'operation_latex': operation_latex,
        'expression_latex': expr_latex,
        'result_latex': result_latex
    }
    return jsonify(response), 200

if __name__ == "__main__":
    app.run()
