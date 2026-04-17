#Scenario 6: Custom Evaluation Metric
#Task: Implement a custom metric weighted_accuracy where class 0 has a weight of 1 and class 1 has a weight of 2.

import numpy as np

def weighted_accuracy(y_true, y_pred):
    
    correct_weight = 0
    total_weight = 0
    
    for true, pred in zip(y_true, y_pred):
        
        weight = 2 if true == 1 else 1
        
        total_weight += weight
        
        if true == pred:
            correct_weight += weight
    
    return correct_weight / total_weight
