import os
import pickle
import logging

from typing import Tuple

# =========================================================
# LOGGING CONFIGURATION
# =========================================================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# =========================================================
# BASE DIRECTORY
# =========================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

MODEL_DIR = os.path.join(
    BASE_DIR,
    "models"
)

# =========================================================
# MODEL FILE PATHS
# =========================================================

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "intent_model.pkl"
)

VECTORIZER_PATH = os.path.join(
    MODEL_DIR,
    "vectorizer.pkl"
)

LABEL_ENCODER_PATH = os.path.join(
    MODEL_DIR,
    "label_encoder.pkl"
)

# =========================================================
# LOAD MACHINE LEARNING FILES
# =========================================================

try:

    # =====================================================
    # LOAD INTENT MODEL
    # =====================================================

    with open(MODEL_PATH, "rb") as file:

        model = pickle.load(file)

    logger.info(
        "Intent model loaded successfully."
    )

    # =====================================================
    # LOAD TF-IDF VECTORIZER
    # =====================================================

    with open(VECTORIZER_PATH, "rb") as file:

        vectorizer = pickle.load(file)

    logger.info(
        "Vectorizer loaded successfully."
    )

    # =====================================================
    # LOAD LABEL ENCODER
    # =====================================================

    with open(
        LABEL_ENCODER_PATH,
        "rb"
    ) as file:

        label_encoder = pickle.load(file)

    logger.info(
        "Label encoder loaded successfully."
    )

except Exception as e:

    logger.error(
        f"Error loading NLP files: {e}"
    )

    raise RuntimeError(
        "Failed to load NLP model files."
    )

# =========================================================
# TEXT PREPROCESSING
# =========================================================

def preprocess_text(
    text: str
) -> str:

    """
    Clean and preprocess input text.
    """

    if not text:
        return ""

    text = text.strip()

    return text

# =========================================================
# PREDICT INTENT
# =========================================================

def predict_intent(
    text: str
) -> Tuple[str, float]:

    """
    Predict user intent using trained NLP model.

    Parameters
    ----------
    text : str
        User input message.

    Returns
    -------
    Tuple[str, float]
        Predicted intent label and confidence score.
    """

    try:

        # =================================================
        # PREPROCESS INPUT
        # =================================================

        cleaned_text = preprocess_text(text)

        if not cleaned_text:

            return "unknown", 0.0

        # =================================================
        # TEXT VECTORIZATION
        # =================================================

        text_vector = vectorizer.transform(
            [cleaned_text]
        )

        # =================================================
        # PREDICT INTENT CLASS
        # =================================================

        predicted_index = model.predict(
            text_vector
        )[0]

        # =================================================
        # DECODE LABEL
        # =================================================

        predicted_label = (
            label_encoder.inverse_transform(
                [predicted_index]
            )[0]
        )

        # =================================================
        # PREDICT CONFIDENCE
        # =================================================

        probabilities = model.predict_proba(
            text_vector
        )[0]

        confidence = float(
            max(probabilities)
        )

        # =================================================
        # LOG PREDICTION
        # =================================================

        logger.info(

            f"Input: {cleaned_text} | "
            f"Intent: {predicted_label} | "
            f"Confidence: {confidence:.2f}"
        )

        # =================================================
        # RETURN RESULT
        # =================================================

        return predicted_label, confidence

    except Exception as e:

        logger.error(
            f"Prediction error: {e}"
        )

        return "error", 0.0

# =========================================================
# TEST EXECUTION
# =========================================================

if __name__ == "__main__":

    print("\n===================================")
    print("      MultiLinguaAI NLP Test")
    print("===================================\n")

    while True:

        user_input = input(
            "Enter Message: "
        )

        if user_input.lower() == "exit":
            break

        intent, confidence = predict_intent(
            user_input
        )

        print(
            f"\nIntent     : {intent}"
        )

        print(
            f"Confidence : {confidence:.2f}\n"
        )
 