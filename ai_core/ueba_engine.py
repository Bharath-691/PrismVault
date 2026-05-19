import pickle
import pandas as pd

def check_user_anomaly(user_id: int, hour_of_day: int, num_rows_requested: int) -> bool:
    """ Returns True if the access pattern looks normal, False if it is anomalous. """
    try:
        with open('saved_models/ueba_isolation_forest.pkl', 'rb') as f:
            model = pickle.load(f)
            
        # Format the context features exactly like the training dataframe
        current_context = pd.DataFrame([[user_id, hour_of_day, num_rows_requested]], 
                                       columns=['user_id', 'hour_of_day', 'num_rows_requested'])
        
        prediction = model.predict(current_context)
        # Isolation forest outputs -1 for anomalies, 1 for normal data
        return True if prediction[0] == 1 else False
    except FileNotFoundError:
        # Fallback if model isn't trained yet
        print("Model file not found! Defaulting to allow session.")
        return True