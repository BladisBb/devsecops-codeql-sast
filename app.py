import ipaddress
import sqlite3
import subprocess

from flask import Flask, request, abort

app = Flask(__name__)


@app.route("/usuario")
def obtener_usuario():
    username = request.args.get("username", "")
    conn = sqlite3.connect("usuarios.db")
    try:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        return str(cursor.fetchall())
    finally:
        conn.close()



@app.route("/ping")
def hacer_ping():
    ip = request.args.get("ip", "")
    try:
        direccion = str(ipaddress.ip_address(ip))
    except ValueError:
        abort(400, "IP no válida")

    resultado = subprocess.run(
        ["ping", "-c", "1", direccion],
        capture_output=True,
        text=True,
        timeout=5,
        check=False,
    )
    return resultado.stdout, 200, {"Content-Type": "text/plain; charset=utf-8"}


if __name__ == "__main__":
    app.run(debug=False)
