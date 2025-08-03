import base64
import hashlib
from Crypto.Cipher import AES
from urllib.parse import urlparse, parse_qs

def extract_token_from_url(url):
    parsed = urlparse(url)
    query = parse_qs(parsed.query)
    return query.get("token", [None])[0]

def evp_bytes_to_key(password, salt, key_len, iv_len):
    """
    Equivalent to OpenSSL's EVP_BytesToKey() with MD5
    This is what CryptoJS uses by default
    """
    dtot = key_len + iv_len
    d = d_i = b''
    while len(d) < dtot:
        d_i = hashlib.md5(d_i + password + salt).digest()
        d += d_i
    return d[:key_len], d[key_len:key_len+iv_len]

def decrypt_cryptojs(ciphertext_b64, password, verbose=False):
    """
    Decrypt data encrypted with CryptoJS.AES.encrypt(message, password)
    """
    # First decode base64 to get the actual encrypted data
    # The token in URL might be double-encoded
    try:
        # Try to decode twice (double base64 encoding)
        first_decode = base64.b64decode(ciphertext_b64)
        # Check if the result looks like base64 (printable chars)
        if all(c in b'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/=' for c in first_decode):
            ciphertext = base64.b64decode(first_decode)
            if verbose:
                print("Detectado dupla codificação base64")
        else:
            ciphertext = first_decode
    except:
        # If double decode fails, use single decode
        ciphertext = base64.b64decode(ciphertext_b64)
    
    # CryptoJS prepends "Salted__" + 8 bytes of salt to the ciphertext
    if ciphertext[:8] == b'Salted__':
        salt = ciphertext[8:16]
        ciphertext = ciphertext[16:]
        if verbose:
            print(f"Salt encontrado: {salt.hex()}")
    else:
        # If no salt header, try with empty salt
        salt = b''
        if verbose:
            print("Nenhum salt encontrado, usando salt vazio")
    
    # Derive key and IV using EVP_BytesToKey (CryptoJS default)
    key, iv = evp_bytes_to_key(password.encode() if isinstance(password, str) else password, salt, 32, 16)
    
    if verbose:
        print(f"Key (hex): {key.hex()}")
        print(f"IV (hex): {iv.hex()}")
    
    # Decrypt
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(ciphertext)
    
    # Remove PKCS7 padding
    pad_len = decrypted[-1]
    if isinstance(pad_len, str):
        pad_len = ord(pad_len)
    
    if verbose:
        print(f"Padding length: {pad_len}")
    
    return decrypted[:-pad_len]

# --- Uso ---

print("=" * 60)
print("    EXTRATOR DE LINKS CRIPTOGRAFADOS")
print("=" * 60)
print()

url = input("Cole a URL completa: ").strip()
password = "391si8WU89ghkDB5"  # String password like in the JavaScript

token = extract_token_from_url(url)
if not token:
    print("❌ Token não encontrado na URL!")
    print("Certifique-se de que a URL contém um parâmetro 'token'")
    exit(1)

print(f"✅ Token extraído com sucesso!")
print(f"📏 Tamanho do token: {len(token)} caracteres")

try:
    # Ask user if they want verbose output
    verbose_input = input("\nMostrar informações detalhadas de depuração? (s/N): ").strip().lower()
    verbose = verbose_input in ['s', 'sim', 'y', 'yes']
    
    if verbose:
        raw_data = base64.b64decode(token)
        print(f"📊 Tamanho dos dados criptografados: {len(raw_data)} bytes")
        
        if raw_data[:8] == b'Salted__':
            print("🔐 Dados contêm cabeçalho 'Salted__' (padrão CryptoJS)")
        else:
            print("⚠️  Dados não contêm cabeçalho 'Salted__'")
    
    print("\n🔓 Descriptografando...")
    plaintext = decrypt_cryptojs(token, password, verbose)
    decoded_text = plaintext.decode('utf-8', errors='replace')
    
    print("\n" + "="*60)
    print("    RESULTADO DA DESCRIPTOGRAFIA")
    print("="*60)
    print()
    print(decoded_text)
    print()
    
    # Try to detect the type of content
    if decoded_text.startswith('magnet:'):
        print("🧲 Link Magnet detectado!")
    elif decoded_text.startswith(('http://', 'https://')):
        print("🔗 URL detectada!")
    elif 'torrent' in decoded_text.lower():
        print("📁 Conteúdo relacionado a torrent detectado!")
    
    print("="*60)
    print("✅ Descriptografia concluída com sucesso!")
        
except Exception as e:
    print(f"\n❌ Erro na descriptografia: {e}")
    
    verbose_debug = input("\nMostrar informações de depuração detalhadas? (s/N): ").strip().lower()
    if verbose_debug in ['s', 'sim', 'y', 'yes']:
        import traceback
        traceback.print_exc()
        
        try:
            raw_data = base64.b64decode(token)
            print(f"\n🔍 Informações de depuração:")
            print(f"Primeiros 32 bytes dos dados: {raw_data[:32].hex()}")
            print(f"Últimos 16 bytes dos dados: {raw_data[-16:].hex()}")
            if len(raw_data) >= 16:
                print(f"Header (primeiros 16 bytes): {raw_data[:16]}")
                if raw_data[:8] == b'Salted__':
                    print(f"Salt: {raw_data[8:16].hex()}")
        except Exception as debug_e:
            print(f"Erro ao obter informações de depuração: {debug_e}")

input("\nPressione Enter para sair...")

