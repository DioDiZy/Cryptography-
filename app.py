from flask import Flask, render_template, request
from cryptography.fernet import Fernet

app = Flask(__name__)

# Membuat key enkripsi
key = Fernet.generate_key()

# Membuat objek Fernet
cipher_suite = Fernet(key)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/encrypt", methods=["POST"])
def encrypt():
    # Mengambil teks dari form
    plaintext = request.form["plaintext"]

    # Mengenkripsi teks
    encrypted_text = cipher_suite.encrypt(
        plaintext.encode()
    ).decode()

    return render_template(
        "result.html",
        result=encrypted_text,
        action="Encrypt"
    )


@app.route("/decrypt", methods=["POST"])
def decrypt():
    try:
        # Mengambil teks terenkripsi dari form
        encrypted_text = request.form["encrypted_text"]

        # Melakukan dekripsi
        decrypted_text = cipher_suite.decrypt(
            encrypted_text.encode()
        ).decode()

    except Exception as e:
        decrypted_text = f"Error: {e}"

    return render_template(
        "result.html",
        result=decrypted_text,
        action="Decrypt"
    )


if __name__ == "__main__":
    app.run(debug=True)