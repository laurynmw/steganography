from stegano import lsb

# Hide a secret message inside an image
secret = "Attack at dawn"
stego_image = lsb.hide("newPic.png", secret)
stego_image.save("secret.png")
print("✅ Message hidden inside secret.png")

# Reveal the hidden message
revealed = lsb.reveal("secret.png")
print("🔍 Revealed message:", revealed)