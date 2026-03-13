from flask import Flask, render_template, request
from cipher.caesar import CaesarCipher
from cipher.Playfair import PlayFairCipher

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/caesar")
def caesar():
    return render_template("caesar.html")


@app.route("/encrypt", methods=["POST"])
def caesar_encrypt():
    text = request.form["inputPlainText"]
    key = int(request.form["inputKeyPlain"])

    Caesar = CaesarCipher()
    encrypted_text = Caesar.encrypt_text(text, key)

    return render_template(
        "caesar.html",
        result=encrypted_text,
        original=text,
        key=key,
        mode="encrypt"
    )


@app.route("/decrypt", methods=["POST"])
def caesar_decrypt():
    text = request.form["inputCipherText"]
    key = int(request.form["inputKeyCipher"])

    Caesar = CaesarCipher()
    decrypted_text = Caesar.decrypt_text(text, key)

    return render_template(
        "caesar.html",
        result=decrypted_text,
        original=text,
        key=key,
        mode="decrypt"
    )

def print_matrix(matrix):
    print("\nPlayfair Matrix:")
    for row in matrix:
        print(" ".join(row))


def main():
    cipher = PlayFairCipher()

    print("=== PLAYFAIR CIPHER APP ===")

    key = input("Enter key: ")

    matrix = cipher.create_playfair_matrix(key)
    print_matrix(matrix)

    print("\n1. Encrypt")
    print("2. Decrypt")

    choice = input("Choose option (1/2): ")

    if choice == "1":
        text = input("Enter plaintext: ")
        result = cipher.playfair_encrypt(text, matrix)
        print("\nEncrypted text:", result)

    elif choice == "2":
        text = input("Enter cipher text: ")
        result = cipher.playfair_decrypt(text, matrix)
        print("\nDecrypted text:", result)

    else:
        print("Invalid choice")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=True)