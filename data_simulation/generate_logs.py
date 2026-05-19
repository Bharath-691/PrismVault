import pandas as pd
import random

def generate_mock_logs():
    data = []
    # Generate 500 normal daytime logs
    for _ in range(500):
        user_id = random.randint(1, 5)          # 5 standard users
        hour = random.randint(9, 17)            # 9 AM to 5 PM
        rows = random.randint(5, 50)            # Low row counts
        data.append([user_id, hour, rows])
        
    df = pd.DataFrame(data, columns=['user_id', 'hour_of_day', 'num_rows_requested'])
    df.to_csv('data_simulation/user_history.csv', index=False)
    print("Successfully generated user_history.csv baseline data.")

if __name__ == "__main__":
    generate_mock_logs()