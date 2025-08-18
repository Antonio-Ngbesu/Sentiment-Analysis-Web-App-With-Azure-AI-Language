import os
from flask import Flask, render_template, request
from azure.core.credentials import AzureKeyCredential
from azure.ai.textanalytics import TextAnalyticsClient
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

AZURE_LANGUAGE_KEY = os.getenv('AZURE_LANGUAGE_KEY')
AZURE_LANGUAGE_ENDPOINT = os.getenv('AZURE_LANGUAGE_ENDPOINT')

# Initialize the Text Analytics Client
text_analytics_client = TextAnalyticsClient(
    endpoint=AZURE_LANGUAGE_ENDPOINT, 
    credential=AzureKeyCredential(AZURE_LANGUAGE_KEY)
)

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    if request.method == 'POST':
        # Print environment check
        print("\n=== Environment Check ===")
        print(f"AZURE_LANGUAGE_ENDPOINT set: {'Yes' if AZURE_LANGUAGE_ENDPOINT else 'No'}")
        print(f"AZURE_LANGUAGE_KEY set: {'Yes' if AZURE_LANGUAGE_KEY else 'No'}")
        
        user_text = request.form.get('user_text')
        if not user_text:
            error = 'Please enter some text.'
        else:
            try:
                print("Analyzing text:", user_text)
                
                # Analyze sentiment
                sentiment_response = text_analytics_client.analyze_sentiment(
                    documents=[user_text]
                )
                
                # Extract entities
                entity_response = text_analytics_client.recognize_entities(
                    documents=[user_text]
                )
                
                # Extract key phrases
                keyphrase_response = text_analytics_client.extract_key_phrases(
                    documents=[user_text]
                )

                # Process results
                result = {
                    'sentiment': {
                        'sentiment': sentiment_response[0].sentiment,
                        'scores': {
                            'positive': sentiment_response[0].confidence_scores.positive,
                            'neutral': sentiment_response[0].confidence_scores.neutral,
                            'negative': sentiment_response[0].confidence_scores.negative
                        }
                    },
                    'entities': [
                        {'text': entity.text, 'category': entity.category}
                        for entity in entity_response[0].entities
                    ],
                    'key_phrases': keyphrase_response[0].key_phrases
                }
                
                print("Analysis result:", result)
                
            except Exception as e:
                error = f"Error: {str(e)}"
                print(f"Detailed error: {e}")
    return render_template('index.html', result=result, error=error)

if __name__ == '__main__':
    app.run(debug=True)