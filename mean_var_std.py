import numpy as np

def calculate(x):
    size_list = len(x)
    
    if size_list != 9:
        raise ValueError("List must contain nine numbers.")
    
    array = np.reshape(x,(3,3))

    

    calculations = {
        'mean': 'mean',
        'variance': 'var',
        'standard deviation': 'std',
        'max': 'max',
        'min': 'min',
        'sum': 'sum'
    }

    result = {}


    for final_name, np_method in calculations.items():

        method = getattr(array, np_method)
        
        result[final_name] = [
            method(axis=0).tolist(),
            method(axis=1).tolist(),
            method().tolist()
        ]

    return result



if __name__ == '__main__':
    print(calculate([0, 1, 2, 3, 4, 5, 6, 7, 8]))