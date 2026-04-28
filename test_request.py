import requests
import base64
import json

# 1. Βάλε εδώ το όνομα μιας δοκιμαστικής φωτογραφίας (π.χ. ένα μπουκάλι)
# Πρέπει η φωτογραφία να βρίσκεται στον ίδιο φάκελο με αυτό το αρχείο
IMAGE_PATH = "IMG_2999.jpg"

# 2. Το URL του τοπικού σου Flask server
API_URL = "http://127.0.0.1:5000/analyze"


def run_test():
    print("🤖 Ξεκινάει η δοκιμή...")

    try:
        # Βήμα 1: Διαβάζουμε την εικόνα και την κάνουμε Base64
        with open(IMAGE_PATH, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode('utf-8')
        print(f"✅ Η εικόνα '{IMAGE_PATH}' μετατράπηκε επιτυχώς σε Base64.")

        # Βήμα 2: Φτιάχνουμε το JSON που περιμένει το Flask
        payload = {
            "image_base64": encoded_string,
            "target_language": "el"  # Ζητάμε μετάφραση στα Ελληνικά
        }

        print("🚀 Στέλνω το request στον AI Server...")

        # Βήμα 3: Χτυπάμε το API (POST request)
        response = requests.post(API_URL, json=payload)

        # Βήμα 4: Διαβάζουμε την απάντηση
        print("-" * 40)
        print(f"Κωδικός Απάντησης (Status Code): {response.status_code}")

        if response.status_code == 200:
            print("🎉 ΕΠΙΤΥΧΙΑ! Δες τι απάντησε ο Server:")
            # Τυπώνουμε το JSON όμορφα (με indent=4)
            print(json.dumps(response.json(), indent=4, ensure_ascii=False))
        else:
            print("⚠️ Ο Server επέστρεψε σφάλμα:")
            print(response.text)

    except FileNotFoundError:
        print(f"❌ Σφάλμα: Δεν βρέθηκε η εικόνα '{IMAGE_PATH}'.")
        print("Βάλε μια φωτογραφία με αυτό το όνομα στον ίδιο φάκελο και ξαναδοκίμασε!")
    except requests.exceptions.ConnectionError:
        print("❌ Σφάλμα Σύνδεσης: Ο Flask Server δεν τρέχει!")
        print("Πρέπει να τρέξεις το 'python run.py' σε ένα άλλο τερματικό πρώτα.")
    except Exception as e:
        print(f"❌ Άγνωστο Σφάλμα: {e}")


if __name__ == "__main__":
    run_test()