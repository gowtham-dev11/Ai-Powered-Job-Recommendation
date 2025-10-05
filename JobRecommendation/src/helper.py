# import fitz # PyMuPDF
# import os 
# from dotenv import load_dotenv
# from openai import OpenAI


# load_dotenv()

# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY


# client = OpenAI(api_key=OPENAI_API_KEY)


# def extract_text_from_pdf(uploaded_file):
#     """
#     Extracts text from a PDF file.
    
#     Args:
#         uploaded_file (str): The path to the PDF file.
        
#     Returns:
#         str: The extracted text.
#     """
#     doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
#     text = ""
#     for page in doc:
#         text += page.get_text()
#     return text



# def ask_openai(prompt, max_tokens=500):
#     """
#     Sends a prompt to the OpenAI API and returns the response.
    
#     Args:
#         prompt (str): The prompt to send to the OpenAI API.
#         model (str): The model to use for the request.
#         temperature (float): The temperature for the response.
        
#     Returns:
#         str: The response from the OpenAI API.
#     """
    

#     response = client.chat.completions.create(
#         model= "gpt-4o",
#         messages=[
#             {
#                 "role": "user",
#                 "content": prompt
#             }
#         ],
#         temperature=0.5,
#         max_tokens=max_tokens
#     )

#     return response.choices[0].message.content
#======================================================================================================

# import fitz # PyMuPDF
# import os 
# from dotenv import load_dotenv
# from google import genai
# from google.genai.errors import APIError

# # Load environment variables from .env file
# load_dotenv()

# # The client will pick up the GOOGLE_API_KEY from the environment
# GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY")

# # Initial check for API Key
# if not GEMINI_API_KEY:
#     # Raise an error if the key is missing to stop the script clearly
#     raise ValueError("GOOGLE_API_KEY not found in environment variables. Please check your .env file.")

# # Initialize the Gemini Client
# client = genai.Client(api_key=GEMINI_API_KEY)


# def extract_text_from_pdf(uploaded_file):
#     """
#     Extracts text from a PDF file using PyMuPDF (fitz).
    
#     Args:
#         uploaded_file (str): The file object from Streamlit's st.file_uploader.
        
#     Returns:
#         str: The extracted text.
#     """
#     # Reset the file pointer to the beginning before reading
#     uploaded_file.seek(0)
    
#     # Open the PDF from the file stream
#     doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
#     text = ""
#     for page in doc:
#         text += page.get_text()
    
#     # Close the document to free resources
#     doc.close()
#     return text


# def ask_openai(prompt, max_tokens=1000): # Default increased to 1000
#     """
#     Sends a prompt to the Gemini API and returns the response.
    
#     Args:
#         prompt (str): The prompt to send to the Gemini API.
#         max_tokens (int): The maximum number of tokens for the response.
        
#     Returns:
#         str: The response from the Gemini API.
#     """
#     try:
#         response = client.models.generate_content(
#             model= "gemini-2.5-flash", 
#             contents=prompt,
#             config=genai.types.GenerateContentConfig(
#                 temperature=0.5,
#                 max_output_tokens=max_tokens 
#             )
#         )
        
#         # Check if text is None due to safety blocks or other issues
#         if not response.text:
#              # Return a detailed message if the response is empty
#              # This will confirm if MAX_TOKENS is still the issue
#              return f"Gemini response was empty. Finish Reason: {response.candidates[0].finish_reason.name if response.candidates else 'N/A'}"
             
#         return response.text
        
#     except APIError as e:
#         # Handle API errors (like quota issues or authentication)
#         return f"Gemini API Error: {e}"
#     except Exception as e:
#         # Handle other potential errors
#         return f"An unexpected error occurred: {e}"
import fitz  # PyMuPDF
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# Load Perplexity Pro API key from environment variable
PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY")

if not PERPLEXITY_API_KEY:
    raise ValueError("PERPLEXITY_API_KEY environment variable not set")

# Set the environment variable for backward compatibility (optional)
os.environ["OPENAI_API_KEY"] = PERPLEXITY_API_KEY

# Initialize OpenAI client with Perplexity's base_url for OpenAI compatibility
client = OpenAI(api_key=PERPLEXITY_API_KEY, base_url="https://api.perplexity.ai")


def extract_text_from_pdf(uploaded_file):
    """
    Extracts text from a PDF file.

    Args:
        uploaded_file (file-like object): The uploaded PDF file.

    Returns:
        str: The extracted text.
    """
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    return text


def ask_perplexity(prompt, max_tokens=500):
    """
    Sends a prompt to the Perplexity Pro API and returns the response.

    Args:
        prompt (str): The prompt to send to the API.
        max_tokens (int): Max tokens for the response.

    Returns:
        str: The response content.
    """
    try:
        response = client.chat.completions.create(
            model="sonar-pro",  # Use Perplexity Pro model
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5,
            max_tokens=max_tokens
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Error calling Perplexity API: {e}")
        return ""
