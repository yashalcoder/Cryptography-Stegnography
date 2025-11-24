from PIL import Image

def bytes_to_bits(data):
    return ''.join(format(byte, '08b') for byte in data)

def bits_to_bytes(bits):
    return bytes([int(bits[i:i+8], 2) for i in range(0, len(bits), 8)])

def hide_data_in_image(image, data_bytes, output_path):
    """
    image: PIL.Image object
    data_bytes: encrypted bytes to hide
    output_path: path to save stego image
    """
    img = image.convert('RGB')
    pixels = list(img.getdata())
    
    # Store length as first 4 bytes (32 bits)
    data_length = len(data_bytes)
    length_bytes = data_length.to_bytes(4, byteorder='big')
    
    # Combine length + actual data
    full_data = length_bytes + data_bytes
    data_bits = bytes_to_bits(full_data)

    if len(data_bits) > len(pixels)*3:
        raise ValueError("Data too large for image")

    new_pixels = []
    bit_idx = 0
    for pixel in pixels:
        r, g, b = pixel
        if bit_idx < len(data_bits):
            r = (r & ~1) | int(data_bits[bit_idx]); bit_idx += 1
        if bit_idx < len(data_bits):
            g = (g & ~1) | int(data_bits[bit_idx]); bit_idx += 1
        if bit_idx < len(data_bits):
            b = (b & ~1) | int(data_bits[bit_idx]); bit_idx += 1
        new_pixels.append((r, g, b))

    img.putdata(new_pixels)
    img.save(output_path)

def extract_data_from_image(image):
    """
    image: PIL.Image object
    Returns: extracted bytes (reads length from first 4 bytes)
    """
    img = image.convert('RGB')
    pixels = list(img.getdata())
    
    # First, extract 4 bytes (32 bits) to get the length
    length_bits = ''
    bit_count = 0
    for pixel in pixels:
        for color in pixel:
            if bit_count < 32:
                length_bits += str(color & 1)
                bit_count += 1
            else:
                break
        if bit_count >= 32:
            break
    
    # Convert length bits to integer
    data_length = int.from_bytes(bits_to_bytes(length_bits), byteorder='big')
    
    # Now extract the actual data
    total_bits_needed = (4 + data_length) * 8  # length + data
    bits = ''
    bit_count = 0
    
    for pixel in pixels:
        for color in pixel:
            if bit_count < total_bits_needed:
                bits += str(color & 1)
                bit_count += 1
            else:
                break
        if bit_count >= total_bits_needed:
            break
    
    # Convert to bytes and skip the first 4 bytes (length header)
    all_bytes = bits_to_bytes(bits)
    return all_bytes[4:]  # Skip length header, return only data