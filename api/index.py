from flask import Flask, render_template, request
import time
import json

app = Flask(__name__, template_folder="../templates")


def rabin_karp_steps(text, pattern, d=256, q=101):

    n = len(text)
    m = len(pattern)

    matches = []
    steps = []

    if m == 0:
        return matches, steps

    if m > n:
        return matches, steps

    h = pow(d, m - 1) % q

    p = 0
    t = 0

    # Initial hash values
    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    # Sliding Window
    for s in range(n - m + 1):

        window = text[s:s + m]

        current_step = {
            "index": s,
            "window": window,
            "pattern_hash": p,
            "window_hash": t,
            "match": False
        }

        # Hash match
        if p == t:

            # Verify character by character
            if window == pattern:
                current_step["match"] = True
                matches.append(s)

        steps.append(current_step)

        # Rolling Hash
        if s < n - m:

            t = (
                d * (t - ord(text[s]) * h)
                + ord(text[s + m])
            ) % q

            if t < 0:
                t += q

    return matches, steps


@app.route("/", methods=["GET", "POST"])
def home():

    matches = []
    steps = []

    execution_time = None

    txt_length = 0
    pat_length = 0

    text = ""
    pattern = ""

    base = 256
    mod = 101

    if request.method == "POST":

        text = request.form.get("text", "")
        pattern = request.form.get("pattern", "")

        base = int(request.form.get("base", 256))
        mod = int(request.form.get("mod", 101))

        start_time = time.time()

        matches, steps = rabin_karp_steps(
            text,
            pattern,
            base,
            mod
        )

        execution_time = time.time() - start_time

        txt_length = len(text)
        pat_length = len(pattern)

    return render_template(
        "index.html",
        matches=matches,
        total_matches=len(matches),
        steps=json.dumps(steps),
        execution_time=execution_time,
        txt_length=txt_length,
        pat_length=pat_length,
        text=text,
        pattern=pattern,
        base=base,
        mod=mod
    )


app = app

if __name__ == "__main__":
    app.run(debug=True)