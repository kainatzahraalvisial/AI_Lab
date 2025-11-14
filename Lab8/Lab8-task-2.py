import numpy as np
import pandas as pd
from collections import Counter


customers = ['John', 'Rachel', 'Ruth', 'Tom', 'Neil']
X_train = np.array([
    [35, 35, 3],  
    [22, 50, 2],  
    [63, 200, 1], 
    [59, 170, 1], 
    [25, 40, 4]   
])
y_train = np.array(['Yes', 'No', 'No', 'No', 'Yes'])
test_point = np.array([37, 50, 2])
k = 3

distances = np.sum(np.abs(X_train - test_point), axis=1)

results = pd.DataFrame({
    'Customer': customers,
    'Distance': distances,
    'Response': y_train
})


nearest_neighbors = results.sort_values(by='Distance').head(k)
print("3 Nearest Neighbors:\n", nearest_neighbors)


neighbor_responses = nearest_neighbors['Response']
majority_vote = Counter(neighbor_responses).most_common(1)[0][0]

print(f"\nResponses from {k} neighbors: {list(neighbor_responses)}")
print(f"Predicted Response for David (k={k}): **{majority_vote}**")