from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


def detect_emotion(text):

    analyzer = SentimentIntensityAnalyzer()

    scores = analyzer.polarity_scores(text)

    compound = scores['compound']

    if compound >= 0.6:
        emotion = "excited"
        explanation = "Strong positive sentiment detected."
    elif compound >= 0.2:
        emotion = "happy"
        explanation = "Moderate positive sentiment detected."
    elif compound > -0.2:
        emotion = "neutral"
        explanation = "Neutral sentiment detected."
    elif compound > -0.6:
        emotion = "sad"
        explanation = "Negative sentiment detected."
    else:
        emotion = "angry"
        explanation = "Strong negative sentiment detected."

    intensity = abs(compound)

    return emotion, intensity, explanation