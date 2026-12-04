'''Executing this function initiates the analysis of a string of text
and determines the dominant emotion.'''

from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Analyzer")

@app.route("/emotionDetector")
def detector_output():
    '''Sends the text input from the user to the emotion_detector method'''
    text_to_analyze = request.args.get('textToAnalyze')
    response = emotion_detector(text_to_analyze)

    if response['dominant_emotion'] is None:
        output_text = "Invalid text! Please try again!"
    else:
        output_text = (
            f"For the given statement, the system response is 'anger':{response['anger']},"
            f"'disgust':{response['disgust']}, 'fear':{response['fear']}, 'joy':{response['joy']}"
            f"and 'sadness':{response['sadness']}."
            f"The dominant emotion is {response['dominant_emotion']}."
        )
    return output_text

@app.route("/")
def render_index_page():
    '''Display the interface html'''
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
