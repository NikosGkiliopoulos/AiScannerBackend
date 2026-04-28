import requests
import os
from io import BytesIO
from dotenv import load_dotenv

# Φορτώνουμε τις μεταβλητές (API Key, Model ID) από το .env αρχείο
load_dotenv()


def detect_object(image):
    """
    Στέλνει την Pillow εικόνα στο Roboflow API και επιστρέφει το κορυφαίο label.
    """
    try:
        # 1. ΠΡΟΕΤΟΙΜΑΣΙΑ ΕΙΚΟΝΑΣ
        # Μετατρέπουμε την Pillow εικόνα σε JPEG bytes για την αποστολή
        buffered = BytesIO()
        image.save(buffered, format="JPEG")
        img_bytes = buffered.getvalue()

        # 2. ΠΑΡΑΜΕΤΡΟΙ ROBOLFLOW
        api_key = os.getenv("ROBOFLOW_API_KEY")
        # Πρέπει να είναι στη μορφή: project-name/version (π.χ. my-first-project-h3s9g/1)
        model_id = os.getenv("ROBOFLOW_MODEL")

        if not api_key or not model_id:
            return None, "Λείπουν τα Roboflow Keys από το αρχείο .env"

        # 3. ΤΟ URL ΚΑΙ ΟΙ ΠΑΡΑΜΕΤΡΟΙ
        # Χρησιμοποιούμε το endpoint 'detect' για Object Detection
        url = f"https://detect.roboflow.com/{model_id}"

        # Ορίζουμε το confidence στο 40% για να είμαστε σίγουροι ότι θα πιάσει το μπουκάλι
        params = {
            "api_key": api_key,
            "confidence": 15
        }

        # 4. Η ΚΛΗΣΗ (REQUEST)
        # Στέλνουμε την εικόνα ως αρχείο (multipart/form-data)
        files = {
            "file": ("image.jpg", img_bytes, "image/jpeg")
        }

        response = requests.post(url, params=params, files=files)

        # Έλεγχος αν το API απάντησε με σφάλμα (π.χ. 401, 404, 400)
        if response.status_code != 200:
            return None, f"Roboflow API Error ({response.status_code}): {response.text}"

        # 5. ΔΙΑΒΑΣΜΑ ΑΠΟΤΕΛΕΣΜΑΤΟΣ
        result = response.json()

        # Ελέγχουμε αν υπάρχουν προβλέψεις (predictions)
        if "predictions" in result and len(result["predictions"]) > 0:
            # Παίρνουμε την πρώτη πρόβλεψη (αυτή με το μεγαλύτερο confidence)
            top_prediction = result["predictions"][0]
            label = top_prediction["class"]

            # Εκτύπωση στην κονσόλα του server για επιβεβαίωση
            confidence_pct = top_prediction['confidence'] * 100
            print(f"✅ Roboflow Detected: {label} ({confidence_pct:.1f}%)")

            return label, None

        # Αν η λίστα είναι άδεια, το AI δεν αναγνώρισε κάτι με σιγουριά
        return "Unknown", None

    except Exception as e:
        print(f"❌ Roboflow Connection Error: {e}")
        return None, str(e)