from deep_translator import GoogleTranslator


def translate_text(text, target_language="el"):
    """
    Παίρνει την Αγγλική λέξη από το AI (π.χ. 'bottle')
    και επιστρέφει την Ελληνική μετάφραση ('μπουκάλι').
    """
    try:
        # Έλεγχος αν υπάρχει κείμενο
        if not text:
            return None, "Δεν δόθηκε κείμενο για μετάφραση"

        # Κάνουμε τη μετάφραση (από όποια γλώσσα κι αν είναι, προς τα Ελληνικά 'el')
        translated = GoogleTranslator(source='auto', target=target_language).translate(text)

        return translated, None

    except Exception as e:
        print(f"Translation Error: {e}")
        return None, f"Σφάλμα μετάφρασης: {str(e)}"