import numpy as np
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# Load preprocessed tokenizer and PCA scaler
with open('/Users/simonbeckmann/examiaiaiaiamiam/Exam_delivery/data/pickle/preprocessed_data.pkl', 'rb') as f:
    data = pickle.load(f)

tokenizer = data['tokenizer']

# Load the trained model
model = load_model('/Users/simonbeckmann/examiaiaiaiamiam/Exam_delivery/models/best_model.keras')

# Parameters
MAX_SEQUENCE_LENGTH = 100  # Ensure this matches your training preprocessing

# Function to preprocess text input
def preprocess_text(text, tokenizer, max_length=MAX_SEQUENCE_LENGTH):
    """
    Preprocesses text input using the tokenizer and pads it to the required length.
    """
    sequences = tokenizer.texts_to_sequences([text])
    padded = pad_sequences(sequences, maxlen=max_length, padding='post', truncating='post')
    return padded

# Function for inference
def predict_stock_impact(numerical_input, text_input):
    """
    Generates a stock prediction based on numerical and text inputs.
    
    Parameters:
    - numerical_input (list): A list of numerical features.
    - text_input (str): A text input, such as a news headline.
    
    Returns:
    - dict: A dictionary containing the prediction.
    """
    # Convert numerical input to numpy array
    numerical_input = np.array([numerical_input])

    # Preprocess text input
    text_input_processed = preprocess_text(text_input, tokenizer)

    # Predict using the model
    prediction = model.predict({'numerical_input': numerical_input, 'text_input': text_input_processed})

    return {'prediction': prediction.tolist()}

# Example usage
if __name__ == '__main__':
    # Replace these inputs with actual data
    numerical_example = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0]  # Example numerical features
    text_example = "5 procent expected sales for  MSFT."

    # Perform inference
    result = predict_stock_impact(numerical_example, text_example)

if result['prediction'][0][0] > 0.5:
    print("Positive stock impact predicted.")
else:
    print("Negative stock impact predicted.")