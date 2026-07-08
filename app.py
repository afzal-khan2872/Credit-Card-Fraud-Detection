from flask import Flask, request, jsonify
import pickle 
import numpy as np


app=Flask(__name__)


#load model
with open("model/model.pkl","rb") as f:
    model=pickle.load(f)

with open("model/scaler.pkl","rb") as f:
    scaler=pickle.load(f)



#home route
@app.route("/")
def home():
    return "fraud detection API running"


# prediction
@app.route("/predict", methods=["POST"])
def predict():
    data=request.json               # we take user
    features=np.array(list(data.values())).reshape(1,-1)

    # scaler
    features=scaler.transform(features)    
    #predcition
    predictions=model.predict(features)

    #prediction[0]
    predicted_value = int(predictions[0])
    if predicted_value==1:
        return f'prediction : "legtimate Transaction"'
    else:
        return f'prediction : "Fraudulend Transaction"'
        









if __name__=="__main__":
    app.run()
