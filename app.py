import ipaddress
import sqlite3
import subprocess

from flask import Flask, request, abort

app = Flask(__name__)


# Corrección 1: SQL Injection (CWE-89)
# Se usa una consulta parametrizada: el valor viaja separado del SQL.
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


# Corrección 2: Command Injection (CWE-78)
# Se valida que la entrada sea una IP real y se ejecuta sin shell, con lista de argumentos.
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


# Corrección 3: modo debug de Flask (CWE-489)
# debug=True expone la consola interactiva de Werkzeug; en producción va apagado.
if __name__ == "__main__":
    app.run(debug=False)
