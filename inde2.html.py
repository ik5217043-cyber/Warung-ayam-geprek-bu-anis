import secrets
import string

def generate_strong_password(length=16):
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(chars) for _ in range(length))
    return password

print("Password kuat Anda:", generate_strong_password())
import hashlib
import requests

def check_password_breach(password):
    sha1 = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    prefix = sha1[:5]
    suffix = sha1[5:]

    res = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")
    if res.status_code != 200:
        return "Error checking password"

    hashes = (line.split(':') for line in res.text.splitlines())
    for h, count in hashes:
        if h == suffix:
            return f"Password ditemukan bocor sebanyak {count} kali!"
    return "Password aman (belum ditemukan bocor)."

print(check_password_breach("password_anda"))
