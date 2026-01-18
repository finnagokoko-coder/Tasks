from PIL import Image
import os

def encrypt_image(image_path, key, output_path, method, value):
    try:
        # Validate input path
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Input image not found: {image_path}")
        
        # Validate output directory
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            raise FileNotFoundError(f"Output directory does not exist: {output_dir}")
        
        # Validate output extension
        if not output_path.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
            raise ValueError("Output path must have a valid image extension like .png, .jpg, .jpeg, or .bmp")
        
        img = Image.open(image_path)
        pixels = list(img.getdata())
        
        encrypted_pixels = []
        if method == 'xor':
            key_bytes = key.encode('utf-8')
            key_len = len(key_bytes)
            for i, pixel in enumerate(pixels):
                if img.mode == 'RGBA':
                    r, g, b, a = pixel
                    k = key_bytes[i % key_len]
                    encrypted_pixels.append((r ^ k, g ^ k, b ^ k, a ^ k))
                else:
                    r, g, b = pixel[:3]
                    k = key_bytes[i % key_len]
                    encrypted_pixels.append((r ^ k, g ^ k, b ^ k))
        elif method == 'swap':
            for pixel in pixels:
                if img.mode == 'RGBA':
                    r, g, b, a = pixel
                    encrypted_pixels.append((b, g, r, a))  # Swap R and B
                else:
                    r, g, b = pixel[:3]
                    encrypted_pixels.append((b, g, r))  # Swap R and B
        elif method == 'math':
            val = int(value)
            for pixel in pixels:
                if img.mode == 'RGBA':
                    r, g, b, a = pixel
                    encrypted_pixels.append(((r + val) % 256, (g + val) % 256, (b + val) % 256, a))
                else:
                    r, g, b = pixel[:3]
                    encrypted_pixels.append(((r + val) % 256, (g + val) % 256, (b + val) % 256))
        else:
            raise ValueError("Invalid method. Choose 'xor', 'swap', or 'math'")
        
        encrypted_img = Image.new(img.mode, img.size)
        encrypted_img.putdata(encrypted_pixels)
        
        # Convert to RGB for JPEG to avoid alpha issues
        if output_path.lower().endswith(('.jpg', '.jpeg')):
            encrypted_img = encrypted_img.convert('RGB')
        
        encrypted_img.save(output_path)
        print(f"Encrypted image saved to {output_path}")
    except FileNotFoundError as e:
        print(f"File error: {e}")
    except ValueError as e:
        print(f"Validation error: {e}")
    except Exception as e:
        print(f"Error during encryption: {e}")

def decrypt_image(image_path, key, output_path, method, value):
    try:
        # Validate input path
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Input image not found: {image_path}")
        
        # Validate output directory
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            raise FileNotFoundError(f"Output directory does not exist: {output_dir}")
        
        # Validate output extension
        if not output_path.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
            raise ValueError("Output path must have a valid image extension like .png, .jpg, .jpeg, or .bmp")
        
        img = Image.open(image_path)
        pixels = list(img.getdata())
        
        decrypted_pixels = []
        if method == 'xor':
            key_bytes = key.encode('utf-8')
            key_len = len(key_bytes)
            for i, pixel in enumerate(pixels):
                if img.mode == 'RGBA':
                    r, g, b, a = pixel
                    k = key_bytes[i % key_len]
                    decrypted_pixels.append((r ^ k, g ^ k, b ^ k, a ^ k))
                else:
                    r, g, b = pixel[:3]
                    k = key_bytes[i % key_len]
                    decrypted_pixels.append((r ^ k, g ^ k, b ^ k))
        elif method == 'swap':
            for pixel in pixels:
                if img.mode == 'RGBA':
                    r, g, b, a = pixel
                    decrypted_pixels.append((b, g, r, a))  # Swap back R and B
                else:
                    r, g, b = pixel[:3]
                    decrypted_pixels.append((b, g, r))  # Swap back R and B
        elif method == 'math':
            val = int(value)
            for pixel in pixels:
                if img.mode == 'RGBA':
                    r, g, b, a = pixel
                    decrypted_pixels.append(((r - val) % 256, (g - val) % 256, (b - val) % 256, a))
                else:
                    r, g, b = pixel[:3]
                    decrypted_pixels.append(((r - val) % 256, (g - val) % 256, (b - val) % 256))
        else:
            raise ValueError("Invalid method. Choose 'xor', 'swap', or 'math'")
        
        decrypted_img = Image.new(img.mode, img.size)
        decrypted_img.putdata(decrypted_pixels)
        
        # Convert to RGB for JPEG to avoid alpha issues
        if output_path.lower().endswith(('.jpg', '.jpeg')):
            decrypted_img = decrypted_img.convert('RGB')
        
        decrypted_img.save(output_path)
        print(f"Decrypted image saved to {output_path}")
    except FileNotFoundError as e:
        print(f"File error: {e}")
    except ValueError as e:
        print(f"Validation error: {e}")
    except Exception as e:
        print(f"Error during decryption: {e}")

# Example usage
if __name__ == "__main__":
    action = input("Enter 'encrypt' or 'decrypt': ").strip().lower()
    image_path = input("Enter image path: ").strip().strip('"')
    key = input("Enter encryption key (for xor): ").strip()
    output_path = input("Enter output path: ").strip().strip('"')
    method = input("Enter method ('xor', 'swap', 'math'): ").strip().lower()
    value = input("Enter value (for math, integer; ignored for others): ").strip()
    
    if action == 'encrypt':
        encrypt_image(image_path, key, output_path, method, value)
    elif action == 'decrypt':
        decrypt_image(image_path, key, output_path, method, value)
    else:
        print("Invalid action.")