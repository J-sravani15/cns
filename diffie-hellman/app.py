from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def mod_power(base, exp, mod):
    result = 1
    base %= mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp //= 2
    return result

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# ✅ Primitive roots
def find_primitive_roots(q):
    roots = []
    required_set = set(range(1, q))

    for g in range(2, q):
        actual_set = set()
        for power in range(1, q):
            actual_set.add(mod_power(g, power, q))
        if actual_set == required_set:
            roots.append(g)

    return roots

# ✅ AJAX ROUTE
@app.route("/get_roots", methods=["POST"])
def get_roots():
    data = request.get_json()
    q = int(data.get("q", 0))

    if not is_prime(q):
        return jsonify({"error": "Not a prime number"})

    roots = find_primitive_roots(q)
    return jsonify({"roots": roots})


@app.route("/", methods=["GET", "POST"])
def index():
    q = alpha = xa = xb = ""
    ya = yb = ka = kb = ""
    message = ""

    if request.method == "POST":
        q = request.form.get("q", "")
        alpha = request.form.get("alpha", "")
        xa = request.form.get("xa", "")
        xb = request.form.get("xb", "")

        try:
            q_num = int(q)
            alpha_num = int(alpha)
            xa_num = int(xa)
            xb_num = int(xb)

            if not is_prime(q_num):
                message = "q must be prime"

            elif not (1 < xa_num < q_num and 1 < xb_num < q_num):
                message = "1 < XA, XB < q required"

            else:
                ya = mod_power(alpha_num, xa_num, q_num)
                yb = mod_power(alpha_num, xb_num, q_num)
                ka = mod_power(yb, xa_num, q_num)
                kb = mod_power(ya, xb_num, q_num)

        except:
            message = "Enter valid values"

    return render_template("index.html",
                           q=q, alpha=alpha, xa=xa, xb=xb,
                           ya=ya, yb=yb, ka=ka, kb=kb,
                           message=message)


if __name__ == "__main__":
    app.run(debug=True)