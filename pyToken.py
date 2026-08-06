import base64, hmac, hashlib
from Crypto.Cipher import AES

b64_part, mac_hex = token.split(":")
raw = base64.b64decode(b64_part)
iv, ciphertext = raw[:16], raw[16:]

# verify MAC (adjust to match what's actually MAC'd)
expected_mac = hmac.new(mac_key, iv + ciphertext, hashlib.sha256).hexdigest()
if not hmac.compare_digest(expected_mac, mac_hex):
    raise ValueError("MAC mismatch")

cipher = AES.new(k_enc, AES.MODE_CBC, iv)
padded = cipher.decrypt(ciphertext)
pad_len = padded[-1]
plaintext = padded[:-pad_len]
print(plaintext.decode())  # user=123&role=user
