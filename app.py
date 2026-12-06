
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>SHAR7 Dashboard</title>
        <style>
            * { box-sizing: border-box; }

            body {
                margin: 0;
                background: #090909;
                color: white;
                font-family: Arial, sans-serif;
                min-height: 100vh;
                display: grid;
                place-items: center;
            }

            .card {
                width: min(90%, 420px);
                padding: 40px;
                background: #151515;
                border: 1px solid #303030;
                border-radius: 18px;
                text-align: center;
            }

            h1 { letter-spacing: 4px; }

            p { color: #999; }

            .status {
                display: inline-block;
                margin-top: 15px;
                padding: 10px 18px;
                border-radius: 8px;
                background: white;
                color: black;
            }
        </style>
    </head>

    <body>
        <div class="card">
            <h1>SHAR7</h1>
            <p>Dashboard is coming soon.</p>
            <span class="status">SYSTEM ONLINE</span>
        </div>
    </body>
    </html>
    """)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
