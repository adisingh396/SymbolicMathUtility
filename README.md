# Symbolic Math Utility

Symbolic Math Utility is a web application that allows users to perform symbolic mathematical operations such as differentiation, integration, and partial differentiation. The application features a modern UI with both dark and light modes and provides real-time results with smooth transitions.

## Features
- **Symbolic Derivatives:** Calculate the derivative of a mathematical expression.
- **Integrals:** Compute the integral of a given function.
- **Partial Derivatives:** Calculate partial derivatives with respect to a specified variable.
- **Dark/Light Mode:** Toggle between dark and light themes.
- **Smooth Animations:** UI transitions are powered by Framer Motion.
- **Error Handling:** Displays meaningful error messages when computations fail.

## Tech Stack
### Frontend
- React.js
- Tailwind CSS
- Framer Motion
- KaTeX for mathematical notation
- Axios for API communication

### Backend
- Flask (Python)
- SymPy for symbolic math calculations

## Installation

### Prerequisites
- Node.js and npm
- Python 3.9+
- pip

### Clone the Repository
```bash
git clone https://github.com/adisingh396/SymbolicMathUtility.git
cd SymbolicMathUtility
```

### Frontend Setup
```bash
cd frontend
npm ci --legacy-peer-deps
```

### Backend Setup
From the repository root in a second terminal, run
```bash
cd backend
python -m pip install -r requirements.txt
python app.py
```

### Running the Frontend
In the first terminal, from `frontend/`, run
```bash
npm start
```

### Access the Application
Visit http://localhost:3000 in your browser. The development server proxies
`/compute` to Flask on port 5000.

### Run the built app with Flask
From `frontend/`, run `BUILD_PATH=../backend/static npm run build` in a POSIX shell.
In PowerShell, set `$env:BUILD_PATH = '../backend/static'` and run `npm run build`.
Start Flask as above and open http://127.0.0.1:5000. The frontend uses the same
host as the API, so there is no separate React server to start.

### Usage
- Enter the mathematical expression in the input field.  
- Select the operation (Derivative, Integral, or Partial Derivative).  
- Derivatives and integrals use the only variable in the expression, or `x` for constants and multivariable expressions.
- For partial derivatives, enter the exact variable name. In `X^2 + x`, choosing `X` gives `2*X` and choosing `x` gives `1`.
- Click **"Compute"** to get the result.  
- The result will be displayed along with the formatted mathematical notation.  

### Contributing
Feel free to open issues or submit PRs to improve the functionality or UI.
