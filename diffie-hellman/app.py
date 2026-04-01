from flask import Flask, render_template, request

app = Flask(__name__)

# Fast modular exponentiation
def mod_power(base, exp, mod):
    result = 1
    base %= mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp //= 2
    return result

# Function to find primitive root (simple method)
def find_primitive_root(q):
    for alpha in range(2, q):
        values = set()
        for i in range(1, q):
            values.add(mod_power(alpha, i, q))
        if len(values) == q - 1:
            return alpha
    return None

@app.route("/", methods=["GET", "POST"])
def index():
    q = xa = xb = ""
    ya = yb = ka = kb = alpha = ""
    message = ""

    if request.method == "POST":
        q = request.form.get("q", "").strip()
        xa = request.form.get("xa", "").strip()
        xb = request.form.get("xb", "").strip()

        if not q or not xa or not xb:
            message = "Please enter all values."
        else:
            try:
                q_num = int(q)
                xa_num = int(xa)
                xb_num = int(xb)

                if q_num <= 1 or xa_num <= 0 or xb_num <= 0:
                    message = "Enter valid positive values."
                else:
                    # AUTO primitive root
                    alpha = find_primitive_root(q_num)

                    if alpha is None:
                        message = "Primitive root not found."
                    else:
                        ya = mod_power(alpha, xa_num, q_num)
                        yb = mod_power(alpha, xb_num, q_num)
                        ka = mod_power(yb, xa_num, q_num)
                        kb = mod_power(ya, xb_num, q_num)

            except ValueError:
                message = "All values must be numbers."

    return render_template(
        "index.html",
        q=q, xa=xa, xb=xb,
        ya=ya, yb=yb, ka=ka, kb=kb,
        alpha=alpha,
        message=message
    )

if __name__ == "__main__":
    app.run(debug=True)