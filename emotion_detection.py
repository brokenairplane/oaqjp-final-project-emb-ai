import requests
import json

def emotion_detector(text_to_analyze ):
    '''Determines the emotion of the text_to_analyze'''
    # URL of the sentiment analysis service
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    inputObj = { "raw_document": { "text": text_to_analyze } }
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    # Send a POST request
    response = requests.post(url, json=inputObj, headers=header)
    # Parse the JSON response from the API
    formatted_response = json.loads(response.text)
    # Extract the emotion from the response
    emotionsDict = formatted_response["emotionPredictions"][0]['emotion']
    #emotionsKeys = emotionsDict.keys()
    #print(emotionsKeys)
    #emotionsLen = len(emotionsKeys)
    #emotion = emotionsKeys[0]
    emotionTop = ''
    for index, (emotion, rank) in enumerate(emotionsDict.items()):
        if index == 0:
            emotionTop = emotion
        if emotionsDict[emotionTop] < rank:
            emotionTop = emotion
    return emotionTop