#Scenario 8: Model Callbacks
#Task: Implement an EarlyStopping callback that stops training if validation loss doesn’t improve for 3 epochs and restores the best weights.

from tensorflow.keras.callbacks import EarlyStopping

def get_early_stopping():
    
    early_stopping = EarlyStopping(
        monitor='val_loss',        
        patience=3,                
        restore_best_weights=True  
    )
    
    return early_stopping