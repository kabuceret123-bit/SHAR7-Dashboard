
from flask import Flask, render_template_string, request, redirect, url_for
import json
import os

app = Flask(__name__)

CONFIG_FILE = "config.json"

DEFAULT_CONFIG = {
    "bot_name": "SHAR7",
    "welcome_channel": "",
    "welcome_message": "Welcome {user} to {server}!",
    "leave_channel": "",
    "leave_message": "Goodbye {user}!",
    "auto_roles": [],
    "auto_responder": [],
    "levels_enabled": True,
    "automod_enabled": True,
    "tickets_enabled": True,
    "logs_channel": ""
}

def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return {**DEFAULT_CONFIG, **data}
        except (json.JSONDecodeError, OSError):
            pass
    return DEFAULT_CONFIG.copy()

def save_config(data):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

@app.route("/")
def home():
    config = load_config()
    return render_template_string(PAGE, config=config, page="overview")

@app.route("/settings/<page>", methods=["GET", "POST"])
def settings(page):
    allowed = [
        "welcome", "leave", "auto-roles",
        "auto-responder", "levels", "automod",
        "tickets", "logs", "settings"
    ]

    if page not in allowed:
        return redirect(url_for("home"))

    config = load_config()

    if request.method == "POST":
        if page == "welcome":
            config["welcome_channel"] = request.form.get("channel", "")
            config["welcome_message"] = request.form.get("message", "")

        elif page == "leave":
            config["leave_channel"] = request.form.get("channel", "")
            config["leave_message"] = request.form.get("message", "")

        elif page == "levels":
            config["levels_enabled"] = "enabled" in request.form

        elif page == "automod":
            config["automod_enabled"] = "enabled" in request.form

        elif page == "tickets":
            config["tickets_enabled"] = "enabled" in request.form

        elif page == "logs":
            config["logs_channel"] = request.form.get("channel", "")

        elif page == "settings":
            config["bot_name"] = request.form.get("bot_name", "SHAR7")

        save_config(config)
        return redirect(url_for("settings", page=page, saved="1"))

    return render_template_string(
        PAGE, config=config, page=page,
        saved=request.args.get("saved")
    )

PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SHAR7 Dashboard</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    background: #090909;
    color: white;
    font-family: Arial, sans-serif;
}
.layout { display: flex; min-height: 100vh; }
.sidebar {
    width: 245px;
    background: #111;
    border-right: 1px solid #292929;
    padding: 25px 15px;
    flex-shrink: 0;
}
.logo {
    font-size: 25px;
    font-weight: bold;
    letter-spacing: 5px;
    padding: 10px 12px 30px;
}
.nav-title {
    color: #666;
    font-size: 11px;
    margin: 20px 12px 10px;
    text-transform: uppercase;
}
.nav a {
    display: block;
    padding: 12px;
    margin: 4px 0;
    color: #aaa;
    text-decoration: none;
    border-radius: 7px;
    font-size: 14px;
}
.nav a:hover, .nav a.active {
    background: #292929;
    color: white;
}
main { flex: 1; padding: 35px; min-width: 0; }
.top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    border-bottom: 1px solid #292929;
    padding-bottom: 20px;
}
h1 { font-size: 26px; margin: 0; }
.muted { color: #777; font-size: 13px; }
.content { max-width: 850px; margin-top: 35px; }
.card {
    background: #151515;
    border: 1px solid #292929;
    border-radius: 12px;
    padding: 22px;
    margin-bottom: 18px;
}
.stats {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 15px;
}
.stat { font-size: 25px; font-weight: bold; margin-top: 12px; }
label { display: block; margin: 18px 0 8px; color: #ccc; }
input, textarea {
    width: 100%;
    background: #090909;
    color: white;
    border: 1px solid #333;
    border-radius: 7px;
    padding: 12px;
    font-size: 14px;
}
textarea { min-height: 110px; resize: vertical; }
button {
    background: white;
    color: black;
    border: 0;
    border-radius: 7px;
    padding: 12px 22px;
    cursor: pointer;
    font-weight: bold;
    margin-top: 20px;
}
.success {
    background: #202020;
    padding: 13px;
    border-radius: 7px;
    margin-bottom: 18px;
}
@media(max-width:700px) {
    .layout { display: block; }
    .sidebar { width: 100%; border-right: 0; border-bottom: 1px solid #292929; }
    .nav { display: flex; overflow-x: auto; gap: 5px; }
    .nav a { white-space: nowrap; }
    .nav-title { display: none; }
    main { padding: 22px 15px; }
    .stats { grid-template-columns: 1fr; }
}
</style>
</head>
<body>
<div class="layout">
<aside class="sidebar">
<div class="logo">SHAR7</div>
<div class="nav-title">Dashboard</div>
<nav class="nav">
<a href="/" class="{{ 'active' if page == 'overview' else '' }}">Overview</a>
</nav>
<div class="nav-title">Management</div>
<nav class="nav">
{% for name, key in [
('Welcome','welcome'), ('Leave','leave'),
('Auto Roles','auto-roles'), ('Auto Responder','auto-responder'),
('Levels','levels'), ('AutoMod','automod'),
('Tickets','tickets'), ('Logs','logs')
] %}
<a href="/settings/{{ key }}" class="{{ 'active' if page == key else '' }}">{{ name }}</a>
{% endfor %}
</nav>
<div class="nav-title">System</div>
<nav class="nav">
<a href="/settings/settings" class="{{ 'active' if page == 'settings' else '' }}">Settings</a>
</nav>
</aside>

<main>
<div class="top">
<div>
<h1>{{ 'Overview' if page == 'overview' else page.replace('-', ' ').title() }}</h1>
<p class="muted">SHAR7 Bot Management</p>
</div>
<div class="muted">SHAR7 Dashboard</div>
</div>

<div class="content">
{% if saved %}
<div class="success">Settings saved successfully.</div>
{% endif %}

{% if page == 'overview' %}
<div class="stats">
<div class="card"><div class="muted">Bot</div><div class="stat">SHAR7</div></div>
<div class="card"><div class="muted">Dashboard</div><div class="stat">Online</div></div>
<div class="card"><div class="muted">Modules</div><div class="stat">9</div></div>
</div>
<div class="card">
<h3>Welcome to SHAR7</h3>
<p class="muted">Manage your bot settings from one place.</p>
</div>

{% elif page == 'welcome' or page == 'leave' %}
<form method="POST" class="card">
<h3>{{ page.title() }} Configuration</h3>
<label>Channel ID</label>
<input name="channel" value="{{ config['welcome_channel' if page == 'welcome' else 'leave_channel'] }}" placeholder="Enter channel ID">
<label>Message</label>
<textarea name="message">{{ config['welcome_message' if page == 'welcome' else 'leave_message'] }}</textarea>
<button type="submit">Save Changes</button>
</form>

{% elif page == 'levels' or page == 'automod' or page == 'tickets' %}
<form method="POST" class="card">
<h3>{{ page.title() }} Settings</h3>
<label>
<input type="checkbox" name="enabled" style="width:auto"
{{ 'checked' if config[page + '_enabled'] else '' }}>
Enable {{ page.title() }}
</label>
<button type="submit">Save Changes</button>
</form>

{% elif page == 'logs' %}
<form method="POST" class="card">
<h3>Logs Configuration</h3>
<label>Log Channel ID</label>
<input name="channel" value="{{ config['logs_channel'] }}">
<button type="submit">Save Changes</button>
</form>

{% elif page == 'settings' %}
<form method="POST" class="card">
<h3>General Settings</h3>
<label>Bot Name</label>
<input name="bot_name" value="{{ config['bot_name'] }}">
<button type="submit">Save Changes</button>
</form>

{% else %}
<div class="card">
<h3>{{ page.replace('-', ' ').title() }}</h3>
<p class="muted">This module will be configured in a future update.</p>
</div>
{% endif %}
</div>
</main>
</div>
</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
