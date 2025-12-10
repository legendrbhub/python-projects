import qrcode
import os

def generate_upi_qr(upi_id, payee_name="Payee", filename="upi_qr.png"):
    upi_url = f"upi://pay?pa={upi_id}&pn={payee_name}&cu=INR"

    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )
    qr.add_data(upi_url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    save_path = os.path.join(os.getcwd(), filename)
    img.save(save_path)
    print(f"✅ QR code saved at: {save_path}")

upi_id = input("Enter UPI ID (e.g., yourname@upi): ").strip()
payee_name = input("Enter Payee Name: ").strip()

filename = f"{payee_name.lower().replace(' ', '_')}_upi_qr.png"

generate_upi_qr(upi_id, payee_name, filename)
