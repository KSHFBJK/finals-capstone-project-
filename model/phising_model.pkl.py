import pickle

with open('model/phishing_model.pkl', 'wb') as f:
    pickle.dump(your_model, f)
