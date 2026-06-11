 
import os
import pickle
import logging

import pandas as pd

from sklearn.feature_extraction.text import (
    TfidfVectorizer
)

from sklearn.linear_model import (
    LogisticRegression
)

from sklearn.preprocessing import (
    LabelEncoder
)

from sklearn.model_selection import (
    train_test_split
)

from sklearn.metrics import (
    classification_report,
    accuracy_score,
    confusion_matrix
)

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

# =========================================================
# DATASET PATH
# =========================================================

DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "intents_dataset.csv"
)

# =========================================================
# MODEL DIRECTORY
# =========================================================

MODEL_DIR = os.path.join(
    BASE_DIR,
    "models"
)

os.makedirs(
    MODEL_DIR,
    exist_ok=True
)

# =========================================================
# MODEL FILES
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
# LOAD DATASET
# =========================================================

def load_dataset() -> pd.DataFrame:

    """
    Load intent dataset.
    """

    try:

        dataset = pd.read_csv(DATA_PATH)

        logger.info(
            f"Dataset loaded successfully: "
            f"{dataset.shape}"
        )

        return dataset

    except Exception as e:

        logger.error(
            f"Error loading dataset: {e}"
        )

        raise RuntimeError(
            "Failed to load dataset."
        )

# =========================================================
# PREPROCESS DATA
# =========================================================

def preprocess_data(
    dataframe: pd.DataFrame
):

    """
    Prepare training features and labels.
    """

    dataframe = dataframe.dropna()

    X = dataframe["text"].astype(str)

    y = dataframe["intent"].astype(str)

    return X, y

# =========================================================
# TRAIN MODEL
# =========================================================

def train_model():

    """
    Train NLP intent classification model.
    """

    # =====================================================
    # LOAD DATASET
    # =====================================================

    df = load_dataset()

    # =====================================================
    # PREPROCESS DATA
    # =====================================================

    X, y = preprocess_data(df)

    # =====================================================
    # LABEL ENCODING
    # =====================================================

    label_encoder = LabelEncoder()

    y_encoded = label_encoder.fit_transform(y)

    logger.info(
        "Label encoding completed."
    )

    # =====================================================
    # TF-IDF VECTORIZATION
    # =====================================================

    vectorizer = TfidfVectorizer(
        lowercase=True,
        ngram_range=(1, 2),
        stop_words=None
    )

    X_vectorized = vectorizer.fit_transform(X)

    logger.info(
        "Text vectorization completed."
    )

    # =====================================================
    # TRAIN TEST SPLIT
    # =====================================================

    (
        X_train,
        X_test,
        y_train,
        y_test
    ) = train_test_split(

        X_vectorized,
        y_encoded,

        test_size=0.20,

        random_state=42,

        stratify=y_encoded
    )

    logger.info(
        "Train-test split completed."
    )

    # =====================================================
    # MODEL INITIALIZATION
    # =====================================================

    model = LogisticRegression(
        max_iter=1000,
        solver="lbfgs"
    )

    # =====================================================
    # MODEL TRAINING
    # =====================================================

    logger.info(
        "Training model..."
    )

    model.fit(
        X_train,
        y_train
    )

    logger.info(
        "Model training completed."
    )

    # =====================================================
    # MODEL PREDICTION
    # =====================================================

    y_pred = model.predict(X_test)

    # =====================================================
    # MODEL EVALUATION
    # =====================================================

    accuracy = accuracy_score(
        y_test,
        y_pred
    )

    report = classification_report(
        y_test,
        y_pred,
        target_names=label_encoder.classes_
    )

    matrix = confusion_matrix(
        y_test,
        y_pred
    )

    # =====================================================
    # PRINT RESULTS
    # =====================================================

    print("\n======================================")
    print("      MultiLinguaAI NLP Results")
    print("======================================\n")

    print(
        f"Accuracy Score : {accuracy:.4f}"
    )

    print("\nClassification Report:\n")

    print(report)

    print("\nConfusion Matrix:\n")

    print(matrix)

    # =====================================================
    # SAVE MODEL FILES
    # =====================================================

    save_model_files(
        model,
        vectorizer,
        label_encoder
    )

# =========================================================
# SAVE MODEL FILES
# =========================================================

def save_model_files(
    model,
    vectorizer,
    label_encoder
):

    """
    Save trained NLP model files.
    """

    try:

        # =================================================
        # SAVE MODEL
        # =================================================

        with open(
            MODEL_PATH,
            "wb"
        ) as file:

            pickle.dump(
                model,
                file
            )

        # =================================================
        # SAVE VECTORIZER
        # =================================================

        with open(
            VECTORIZER_PATH,
            "wb"
        ) as file:

            pickle.dump(
                vectorizer,
                file
            )

        # =================================================
        # SAVE LABEL ENCODER
        # =================================================

        with open(
            LABEL_ENCODER_PATH,
            "wb"
        ) as file:

            pickle.dump(
                label_encoder,
                file
            )

        logger.info(
            "Model files saved successfully."
        )

        print("\n✅ Model files saved successfully.")

    except Exception as e:

        logger.error(
            f"Error saving model files: {e}"
        )

# =========================================================
# MAIN FUNCTION
# =========================================================

def main():

    """
    Main training execution.
    """

    try:

        train_model()

    except Exception as e:

        logger.error(
            f"Training failed: {e}"
        )

# =========================================================
# SCRIPT EXECUTION
# =========================================================

if __name__ == "__main__":

    main()
 