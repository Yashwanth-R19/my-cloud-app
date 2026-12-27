from flask import Flask, render_template_string, request

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>My Cloud App</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body { font-family: Arial, sans-serif; text-align: center; margin-top: 80px; }
        input, button { padding: 8px 14px; font-size: 16px; }
    </style>
</head>
<body>
    <h1>Welcome to My Cloud App</h1>
    <form method="post">
        <input type="text" name="username" placeholder="Enter your name" required>
        <button type="submit">Submit</button>
    </form>
    {% if name %}
        <h2>Hello, {{ name }}!</h2>
    {% endif %}
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    name = ""
    if request.method == "POST":
        name = request.form.get("username", "").strip()
    return render_template_string(PAGE, name=name)


if __name__ == "__main__":
    app.run()
