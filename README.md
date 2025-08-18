# Azure Sentiment Analysis Web App

This project is part of my Azure AI learning journey, where I'm exploring and implementing real-world applications using Azure's AI services. This web application demonstrates practical use of Azure AI Language service for text analysis.

<img width="997" height="791" alt="image" src="https://github.com/user-attachments/assets/cf6f203d-3f46-46a6-87ad-eb91c46c8f80" />


<img width="997" height="850" alt="image" src="https://github.com/user-attachments/assets/82d27b8d-a804-4d83-a18f-2a5bf6c53513" />


## Project Overview

This Flask-based web application showcases the power of Azure AI Language by providing:

- Detailed sentiment analysis with confidence scores
- Intelligent entity recognition and categorization
- Automated key phrase extraction

Through building this project, I'm learning:

- Integration of Azure AI services in web applications
- Real-world implementation of natural language processing
- Best practices for handling API credentials and requests
- Building user-friendly interfaces for AI applications

## Technical Implementation

This project utilizes:

- **Backend**: Flask (Python web framework)
- **Frontend**: Bootstrap 5.1.3 for responsive design
- **Azure Services**: Azure AI Language for text analysis
- **Security**: Environment variables for credential management

## Features in Detail

1. **Sentiment Analysis**

   - Overall sentiment classification (positive, negative, neutral)
   - Confidence scores with visual progress bars
   - Intuitive color coding for easy interpretation

2. **Entity Recognition**

   - Identifies entities like people, locations, organizations
   - Clear categorization of detected entities
   - Visual highlighting of entities in context

3. **Key Phrase Extraction**
   - Automatically identifies important phrases
   - Helps summarize text content
   - Useful for content analysis

## Setup and Installation

1. Clone this repository
2. Set up your Azure AI Language service:
   - Create a service in Azure Portal
   - Copy your endpoint and key
3. Configure environment:

   ```bash
   # Copy example environment file
   cp .env.example .env

   # Edit .env with your credentials
   AZURE_LANGUAGE_ENDPOINT=your_endpoint_here
   AZURE_LANGUAGE_KEY=your_key_here
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the application:
   ```bash
   python app.py
   ```
6. Visit [http://localhost:5000](http://localhost:5000) in your browser

## Learning Outcomes

Through this project, I've gained practical experience in:

- Setting up and configuring Azure AI services
- Implementing REST API calls to Azure services
- Error handling and user feedback
- Frontend design for AI applications
- Secure credential management

## Future Improvements

As I continue learning, I plan to add:

- [ ] Support for multiple languages
- [ ] Batch text analysis capability
- [ ] Analysis history tracking
- [ ] Export functionality (PDF/CSV)
- [ ] Advanced visualization options
- [ ] Integration with other Azure AI services

## Best Practices Implemented

- Secure API key management using environment variables
- Clean, modular code structure
- Comprehensive error handling
- User-friendly interface design
- Version-controlled dependencies

## Contributing

As a learning project, I welcome suggestions, feedback, and contributions! Feel free to:

- Open issues for bugs or suggestions
- Submit pull requests with improvements
- Share ideas for new features

## License

This project is licensed under the MIT License - see the LICENSE file for details.


