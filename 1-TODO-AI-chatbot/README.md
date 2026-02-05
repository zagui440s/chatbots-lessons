### Step-by-Step Guide to Set Up the Chatbot

***ASSIGNMENT***
- Create a chatbot inside your terminal using the chatterbox library https://github.com/gunthercox/chatterbot-corpus/tree/master/chatterbot_corpus/data/english 
- Once the chatbot is up and running in the terminal, engage with it and see how else you can improve its responses.



1. **Clone the Repository**:
   If the project is hosted on a platform like GitHub, students can clone it using:
   ```bash
   git clone <repository-url>
   cd 1-TODO-AI-chatbot
   ```

2. **Set Up a Virtual Environment**:
   It's a good practice to create a virtual environment to manage dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows use `venv\Scripts\activate`
   ```

3. **Install Requirements**:
   Ensure they have a `requirements.txt` file in the project directory. They can install the necessary packages using:
   ```bash
   pip install -r requirements.txt
   ```

4. **Get OpenAI API Key**:
   Students will need to sign up on the OpenAI website and obtain their API key. They can find instructions on how to do this in the OpenAI documentation.
   - https://platform.openai.com/ 


5. **Set Up Environment Variables**:
   They should set their OpenAI API key as an environment variable. This can be done in various ways depending on the operating system:
   - On macOS/Linux:
     ```bash
     export OPENAI_API_KEY='your-api-key-here'
     ```
   - On Windows:
     ```cmd
     set OPENAI_API_KEY='your-api-key-here'
     ```

6. **Run the Chatbot**:
   After setting up everything, they can run the chatbot. If there's a specific entry point (like a `main.py` file), they can execute:
   ```bash
   python main.py
   ```

7. **Interacting with the Chatbot**:
   They can now start typing their questions into the terminal or the interface provided by the chatbot.

### Additional Tips:
- Make sure students understand the importance of keeping their API key secure and not sharing it publicly.
- Encourage them to read the OpenAI API documentation for better understanding and usage of the API.
- If they encounter any issues, they should check the console for error messages and troubleshoot accordingly.