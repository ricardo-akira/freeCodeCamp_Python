def caesar(text, shift, encrypt=True):

    if not isinstance(shift, int) or isinstance(shift, bool):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    return text.translate(translation_table)

def encrypt(text, shift):
    return caesar(text, shift)
    
def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)

encrypted_text = 'Pbhentr vf sbhaq va hayvxryl cynprf.'
choice = int(input("Encrypt or decrypt? 0/1: "))
while choice != 0 and choice != 1:
    print("Choose a valid option")
    choice = int(input("Encrypt or decrypt? 0/1: "))
if choice == 0:
    print("Message to encrypt: freeCodeCamp")
    encrypted_text = encrypt('freeCodeCamp', 3)
    print("Message decrypted:", encrypted_text)
else:
    print("Message to decrypt: Pbhentr vf sbhaq va hayvxryl cynprf.")
    decrypted_text = decrypt(encrypted_text, 13)
    print("Message decrypted", decrypted_text)
