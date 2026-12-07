# --- FIX FOR LOADING OLD SCIKIT-LEARN MODEL PICKLES ---
import sklearn.linear_model._base as new_base
import sys
import types
import warnings

# Suppress the version warning
warnings.filterwarnings('ignore', category=UserWarning)

# Create a fake module to replace sklearn.linear_model.base
fake_module = types.ModuleType("sklearn.linear_model.base")
fake_module.LinearRegression = new_base.LinearRegression

# Insert fake module into sys.modules
sys.modules["sklearn.linear_model.base"] = fake_module

# Monkey patch to handle old sklearn attributes
class LinearRegressionCompat(new_base.LinearRegression):
    def __setstate__(self, state):
        # Remove incompatible attributes from the old model
        if 'positive' in state:
            state.pop('positive')
        self.__dict__.update(state)
    
    def __getattr__(self, name):
        if name == 'positive':
            return None
        raise AttributeError(f"'{type(self).__name__}' object has no attribute '{name}'")

# Replace the LinearRegression class
fake_module.LinearRegression = LinearRegressionCompat
new_base.LinearRegression = LinearRegressionCompat
# --------------------------------------------------------

import pickle
import json
import numpy as np

__locations = None
__data_columns = None
__model = None

def get_estimated_price(location,sqft,bhk,bath):
    try:
        loc_index = __data_columns.index(location.lower())
    except:
        loc_index = -1

    x = np.zeros(len(__data_columns))
    x[0] = sqft
    x[1] = bath
    x[2] = bhk
    if loc_index>=0:
        x[loc_index] = 1

    return round(__model.predict([x])[0],2)


def load_saved_artifacts():
    print("loading saved artifacts...start")
    global  __data_columns
    global __locations

    with open("./artifacts/columns.json", "r") as f:
        __data_columns = json.load(f)['data_columns']
        __locations = __data_columns[3:]  # first 3 columns are sqft, bath, bhk

    global __model
    if __model is None:
        with open('./artifacts/banglore_home_prices_model.pickle', 'rb') as f:
            __model = pickle.load(f)
    print("loading saved artifacts...done")

def get_location_names():
    return __locations

def get_data_columns():
    return __data_columns

if __name__ == '__main__':
    load_saved_artifacts()
    print(get_location_names())
    print(get_estimated_price('1st Phase JP Nagar',1000, 3, 3))
    print(get_estimated_price('1st Phase JP Nagar', 1000, 2, 2))
    print(get_estimated_price('Kalhalli', 1000, 2, 2)) # other location
    print(get_estimated_price('Ejipura', 1000, 2, 2))  # other location