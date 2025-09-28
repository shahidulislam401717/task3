from flask import Flask, request
import math

app = Flask(__name__)

def gcd(a, b):
    """Calculate Greatest Common Divisor using Euclidean algorithm"""
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    """Calculate Lowest Common Multiple with correct zero handling"""
    if a == 0 and b == 0:
        return 0
    if a == 0:
        return b
    if b == 0:
        return a
    return abs(a * b) // gcd(a, b)

@app.route('/shahidulislam401717_gmail_com', methods=['GET'])
def calculate_lcm():
    try:
        # Get parameters from query string
        x_str = request.args.get('x', '')
        y_str = request.args.get('y', '')
        
        # Try to convert to integers
        try:
            x = int(x_str)
            y = int(y_str)
        except (ValueError, TypeError):
            return "NaN"
        
        # Check if numbers are natural (non-negative integers)
        if x < 0 or y < 0:
            return "NaN"
        
        # Calculate LCM
        result = lcm(x, y)
        
        # Return as plain string (no scientific notation issues in Python)
        return str(result)
        
    except Exception as e:
        return "NaN"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)