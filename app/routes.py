from flask import Blueprint, jsonify, request
from app.services.image_service import process_base64_image
from app.services.ai_service import detect_object
from app.services.translate_service import translate_text

scanBp = Blueprint('scanBp', __name__)


@scanBp.route('/')
def index():
    return jsonify({
        "status": "success",
        "message": "Ο AI Server τρέχει κανονικά!"
    }), 200


@scanBp.route('/analyze', methods=['POST'])
def analyze_img():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Δεν βρέθηκαν δεδομένα"}), 400

    image_base64 = data.get('image_base64')
    # Το κάνουμε default 'el' για Ελληνικά (η βιβλιοθήκη προτιμά μικρά γράμματα)
    target_language = data.get('target_language', 'el')

    if not image_base64:
        return jsonify({"error": "Λείπει η εικόνα"}), 400

        # 1. Ο 1ος Εργάτης καθαρίζει την εικόνα
    image, error = process_base64_image(image_base64)

    if error:
        return jsonify({"error": "Κατεστραμμένο αρχείο εικόνας ή λάθος Base64"}), 400

    # 2. Ο 2ος Εργάτης (AI) παίρνει την καθαρή εικόνα και βρίσκει το αντικείμενο!
    label, ai_error = detect_object(image)

    if ai_error:
        return jsonify({"error": f"Το AI απέτυχε: {ai_error}"}), 500

    # ---------------------------------------------------------
    # 3. Ο 3ος Εργάτης (Μεταφραστής) παίρνει το Αγγλικό label
    # ---------------------------------------------------------
    if label and label != "Unknown":
        # Περνάμε το target_language με .lower() γιατί το deep-translator θέλει 'el', 'en' κλπ.
        translated_label, trans_error = translate_text(label, target_language.lower())

        # Αν η Google πέσει ή δεν έχει ίντερνετ, κρατάμε το Αγγλικό για να μη σκάσει το app!
        if trans_error:
            print(f"Πρόβλημα μετάφρασης: {trans_error}")
            translated_label = label
    else:
        translated_label = "Άγνωστο αντικείμενο"

    # 4. Επιστρέφουμε την τελική απάντηση στο κινητό
    return jsonify({
        "status": "success",
        "object_detected_en": label,  # Εδώ θα λέει π.χ. "bottle"
        "object_detected_translated": translated_label,  # Εδώ θα λέει "μπουκάλι"
        "requested_language": target_language
    }), 200