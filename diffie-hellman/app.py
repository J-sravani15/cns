from flask import Flask, render_template, request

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

@app.route("/", methods=["GET", "POST"])
def index():
    q = alpha = xa = xb = ""
    ya = yb = ka = kb = ""
    message = ""

    if request.method == "POST":
        q = request.form.get("q", "").strip()
        alpha = request.form.get("alpha", "").strip()
        xa = request.form.get("xa", "").strip()
        xb = request.form.get("xb", "").strip()

        if not q or not alpha or not xa or not xb:
            message = "Please enter all values."
        else:
            try:
                q_num = int(q)
                alpha_num = int(alpha)
                xa_num = int(xa)
                xb_num = int(xb)

                if q_num <= 1 or alpha_num <= 0 or xa_num <= 0 or xb_num <= 0:
                    message = "Enter valid positive values."
                else:
                    ya = mod_power(alpha_num, xa_num, q_num)
                    yb = mod_power(alpha_num, xb_num, q_num)
                    ka = mod_power(yb, xa_num, q_num)
                    kb = mod_power(ya, xb_num, q_num)

            except ValueError:
                message = "All values must be numbers."

    return render_template(
        "index.html",
        q=q, alpha=alpha, xa=xa, xb=xb,
        ya=ya, yb=yb, ka=ka, kb=kb,
        message=message
    )

if __name__ == "__main__":
    app.run(debug=True)