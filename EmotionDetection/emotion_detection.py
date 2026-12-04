'''Requests the IBM API analysis of text for its emotional characteristics''' 

import json
import requests

def emotion_detector(text_to_analyze):
    '''Determines the emotion of the text_to_analyze'''
    # URL of the sentiment analysis service
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    input_obj = { "raw_document": { "text": text_to_analyze } }
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    emotion_output = {
        'anger': None,
        'disgust': None,
        'fear': None,
        'joy': None,
        'sadness': None,
        'dominant_emotion': None
        }

    # Send a POST request
    response = requests.post(url, json=input_obj, headers=header)
    status = response.status_code
    if status == 400:
        return emotion_output

    # Parse the JSON response from the API
    formatted_response = json.loads(response.text)
    # Extract the emotion from the response
    emotions_dict = formatted_response["emotionPredictions"][0]['emotion']
    emotion_top = ''
    emotion_output = {
        'anger': 0,
        'disgust': 0,
        'fear': 0,
        'joy': 0,
        'sadness': 0,
        'dominant_emotion': ''
        }

    for index, (emotion, rank) in enumerate(emotions_dict.items()):
        if index == 0:
            emotion_top = emotion
        if emotions_dict[emotion_top] < rank:
            emotion_top = emotion
        emotion_output[emotion] = rank
    emotion_output['dominant_emotion'] = emotion_top
    return emotion_output
