# AI Writing Assistant

A beginner-friendly Streamlit app using the Gemini API.

## Features
- Blog writing
- Email drafting
- Code explanation
- Social media post generation
- Temperature control
- Output formatting (paragraphs, bullets, step-by-step)
- Download generated output as a text file

## Setup (Windows PowerShell)

1. Extract this ZIP file.
2. Open the extracted `AI-Writing-Assistant` folder in VS Code.
3. Open Terminal in VS Code and create/activate a virtual environment:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

5. Create a file named `.env` in the same folder as `app.py`.
6. Add your Gemini API key to `.env`:

   ```env
   GEMINI_API_KEY=your_actual_api_key
   ```

   Do not share your API key or upload `.env` to GitHub.

7. Run the app:

   ```powershell
   streamlit run app.py
   ```

The app opens in your browser. If the selected Gemini model is unavailable for your API key, check Google AI Studio for a currently supported model and update the `model` value in `app.py`.
