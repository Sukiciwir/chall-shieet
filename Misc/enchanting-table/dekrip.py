enchant_dict = {
    'ᔑ': 'a',
    'ʖ': 'b',
    'ᓵ': 'c',
    '↸': 'd',
    'ᒷ': 'e',
    '⎓': 'f',
    '⎔': 'g',
    'ᓭ': 'h',
    '↣': 'i',
    'ᓯ': 'j',
    'ℸ': 'k',
    '⚍': 'l',
    '⍊': 'm',
    '∴': 'n',
    '⋮': 'o',
    '‖': 'p',
    '⨅': 'q',
    '⨆': 'r',
    '⨀': 's',
    '⨂': 't',
    '⨁': 'u',
    '⨃': 'v',
    '⨄': 'w',
    '⨅': 'x',
    '⨇': 'y',
    '⨈': 'z',
    ' ': ' ',
    '.': '.',
    ',': ',',
    "'": "'",
    '"': '"',
    '-': '-',
    '_': '_',
    '!': '!',
    '?': '?',
    '\n': '\n'
}

def enchanting_decode(text):
    return ''.join(enchant_dict.get(ch, ch) for ch in text)

def read_from_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read().strip()
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

def save_to_file(filename, content):
    try:
        # Remove 'encrypted_' prefix if it exists
        if filename.startswith('encrypted_'):
            output_filename = f"decrypted_{filename[10:]}"
        else:
            output_filename = f"decrypted_{filename}"
            
        with open(output_filename, 'w', encoding='utf-8') as file:
            file.write(content)
            file.write('\n')  # Add a newline at the end of the file
        print(f"Decrypted text saved to {output_filename}")
        return True
    except Exception as e:
        print(f"Error saving file: {e}")
        return False

if __name__ == "__main__":
    try:
        print("Choose option:")
        print("1. Decrypt from text file")
        print("2. Input encrypted text manually")
        
        option = input("Enter your choice (1/2): ")
        
        if option == "1":
            filename = input("Enter the text file name: ")
            text = read_from_file(filename)
            if text is not None:
                decoded = enchanting_decode(text)
                save_to_file(filename, decoded)
        elif option == "2":
            text = input("Input encrypted text: ")
            decoded = enchanting_decode(text)
            print("Decrypted text:", decoded)
        else:
            print("Invalid option selected!")
    except Exception as e:
        print("An error occurred:", e)