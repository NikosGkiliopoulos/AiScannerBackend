import base64
from io import BytesIO
from PIL import Image

def process_base64_image(image_base64):
    """
    Δέχεται ένα base64 string, το καθαρίζει και επιστρέφει ένα αντικείμενο Image (Pillow).
    Αν κάτι πάει στραβά, επιστρέφει None και το μήνυμα λάθους.
    """
    try:
        # 1. Καθάρισμα του header αν υπάρχει
        if "," in image_base64:
            image_base64 = image_base64.split(",")[1]

        # 2. Μετατροπή σε bytes
        image_bytes = base64.b64decode(image_base64)

        # 3. Φόρτωση στη μνήμη
        image = Image.open(BytesIO(image_bytes))

        # 4. Resize & Convert
        image = image.convert("RGB")
        image.thumbnail((500, 500))

        # Επιστρέφουμε την έτοιμη εικόνα και "Κανένα λάθος" (None)
        return image, None

    except Exception as e:
        print(f"Σφάλμα στο image_service: {e}")
        # Επιστρέφουμε "Καμία εικόνα" (None) και το λάθος
        return None, str(e)