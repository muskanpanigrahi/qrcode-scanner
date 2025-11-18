import qrcode
from PIL import Image

# Function to generate QR code
def generate_qr_code():
    # Get user input
    data = input("Enter the text or URL to encode: ")
    filename = input("Enter the filename to save (without extension): ")
    
    # QR code configuration
    qr = qrcode.QRCode(
        version=1,  # Controls size (1-40)
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction
        box_size=10,  # Size of each box in pixels
        border=4,  # Minimum border size
    )
    # Add data to QR code
    qr.add_data(data)
    qr.make(fit=True)
    
    # Create the image
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save the image
    img.save(f"{filename}.png")
    print(f"QR Code successfully generated and saved as '{filename}.png'")
    
    # Display the image (optional)
    img.show()

# Advanced version with customization
def generate_custom_qr_code():
    print("=== QR Code Generator ===")
    
    # Get user input
    data = input("\nEnter the text or URL to encode: ")
    filename = input("Enter filename (without extension): ")
    
    # Customization options
    print("\nError Correction Levels:")
    print("1. L - Low (7% error correction)")
    print("2. M - Medium (15% error correction)")
    print("3. Q - Quartile (25% error correction)")
    print("4. H - High (30% error correction)")
    
    error_level = input("Choose error correction level (1-4) [default: 4]: ") or "4"
    
    error_dict = {
        "1": qrcode.constants.ERROR_CORRECT_L,
        "2": qrcode.constants.ERROR_CORRECT_M,
        "3": qrcode.constants.ERROR_CORRECT_Q,
        "4": qrcode.constants.ERROR_CORRECT_H
    }
    
    box_size = int(input("Enter box size (5-20) [default: 10]: ") or "10")
    border_size = int(input("Enter border size (1-10) [default: 4]: ") or "4")
    # Color customization
    fill_color = input("Enter fill color (e.g., black, blue, red) [default: black]: ") or "black"
    back_color = input("Enter background color (e.g., white, yellow) [default: white]: ") or "white"
    
    try:
        # Create QR code instance
        qr = qrcode.QRCode(
            version=1,
            error_correction=error_dict.get(error_level, qrcode.constants.ERROR_CORRECT_H),
            box_size=box_size,
            border=border_size,
        )
        
        # Add data and generate
        qr.add_data(data)
        qr.make(fit=True)
        
        # Create and save image
        img = qr.make_image(fill_color=fill_color, back_color=back_color)
        img.save(f"{filename}.png")
        
        print(f"\n✓ QR Code successfully generated!")
        print(f"✓ Saved as: {filename}.png")
        
        # Show the QR code
        img.show()
        
    except Exception as e:
        print(f"\n✗ Error: {e}")

# Main program
if _name_ == "_main_":
    while True:
        print("\n" + "="*40)
        generate_custom_qr_code()
        
        another = input("\nGenerate another QR code? (yes/no): ").lower()
        if another != "yes":
            print("Thank you for using QR Code Generator!")
            break