enchant_dict = {
    'a': 'ᔑ',
    'b': 'ʖ',
    'c': 'ᓵ',
    'd': '↸',
    'e': 'ᒷ',
    'f': '⎓',
    'g': '⎔',
    'h': 'ᓭ',
    'i': '↣',
    'j': 'ᓯ',
    'k': 'ℸ',
    'l': '⚍',
    'm': '⍊',
    'n': '∴',
    'o': '⋮',
    'p': '‖',
    'q': '⨅',
    'r': '⨆',
    's': '⨀',
    't': '⨂',
    'u': '⨁',
    'v': '⨃',
    'w': '⨄',
    'x': '⨅',
    'y': '⨇',
    'z': '⨈',
}

def enchanting_encode(text):
    return ''.join(enchant_dict.get(ch.lower(), ch) for ch in text)

def read_from_file(filename):
    try:
        with open(filename, 'r') as file:
            return file.read().strip()
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

def save_to_file(filename, content):
    try:
        output_filename = f"encrypted_{filename}"
        with open(output_filename, 'w', encoding='utf-8') as file:
            file.write(content)
        print(f"Encrypted text saved to {output_filename}")
        return True
    except Exception as e:
        print(f"Error saving file: {e}")
        return False

if __name__ == "__main__":
    try:
        print("Choose option:")
        print("1. Encrypt from text file")
        print("2. Input plaintext manually")
        
        option = input("Enter your choice (1/2): ")
        
        if option == "1":
            filename = input("Enter the text file name: ")
            text = read_from_file(filename)
            if text is not None:
                encoded = enchanting_encode(text)
                save_to_file(filename, encoded)
        elif option == "2":
            text = input("Input plaintext: ")
            encoded = enchanting_encode(text)
            print("Encoded text:", encoded)
        else:
            print("Invalid option selected!")
    except Exception as e:
        print("An error occurred:", e)
