# Travel Itinerary Builder

An AI-powered travel itinerary generator that creates personalized travel plans based on your destination, budget, number of travelers, and trip duration.

## Features

- **Personalized Itineraries**: Generate detailed travel itineraries tailored to your specific preferences
- **AI-Powered**: Uses Google's Gemini API for intelligent itinerary creation
- **Comprehensive Planning**: Includes daily activities, accommodation recommendations, transportation options, dining suggestions, and cultural experiences
- **Budget-Aware**: Recommendations adapt based on your budget level (Low, Moderate, High)
- **Multi-Traveler Support**: Plans account for different group sizes and traveler types
- **Input Validation**: Ensures all inputs are valid before generating itineraries
- **User-Friendly Interface**: Built with Streamlit for an intuitive web-based experience

## Project Structure

```
├── apps/
│   └── travel_itinerary_builder/
│       ├── app.py              # Main Streamlit application
│       └── prompts.py
├── config/
│   ├── config.yaml             # Configuration file
│   └── model_config.py          # Model configuration
├── utils/
│   ├── llm_client.py            # Gemini API client
│   ├── itinerary_helper.py      # Prompt building and validation
│   ├── text_helpers.py
│   └── prompts/
│       └── itinerary_prompt.json # Prompt templates
├── main.py
├── requirements.txt
└── README.md
```

## Installation

### Prerequisites
- Python 3.9 or higher
- Google Gemini API key

### Setup Steps

1. **Clone or navigate to the project directory**
   ```bash
   cd GenAi\ Project3
   ```

2. **Create a virtual environment** (optional but recommended)
   ```bash
   python -m venv myenv
   # On Windows
   myenv\Scripts\activate
   # On macOS/Linux
   source myenv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file in the project root and add your Gemini API key:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

5. **Configure the model** (if needed)
   Edit `config/config.yaml` to adjust model parameters like temperature, top_p, and max_output_tokens.

## Usage

### Running the Application

1. Navigate to the app directory
   ```bash
   cd apps/travel_itinerary_builder
   ```

2. Run the Streamlit app
   ```bash
   streamlit run app.py
   ```

3. The app will open in your browser at `http://localhost:8501`

### Using the App

1. **Enter Travel Details**:
   - **Destination**: The place you want to visit
   - **Budget Level**: Low, Moderate, or High
   - **Number of Travellers**: Total people in your group
   - **Number of Days**: Duration of your trip

2. **Generate Itinerary**: Click the "Generate Itinerary" button

3. **View Results**: The AI-generated itinerary will be displayed with recommendations for activities, accommodations, transportation, dining, and cultural experiences

## Configuration

### Model Configuration (`config/model_config.py`)

The application uses the following default model settings:
- **Model**: `gemini-1.5-flash` (or as specified in config.yaml)
- **Temperature**: Controls creativity (0.0-1.0)
- **Top P**: Controls diversity (0.0-1.0)
- **Max Output Tokens**: Maximum response length

Modify these in `config/config.yaml` to customize behavior.

## API Reference

### GeminiClass
Located in `utils/llm_client.py`:
- **`ask(prompt: str) -> str`**: Sends a prompt to the Gemini API and returns the generated itinerary

### Itinerary Helper Functions
Located in `utils/itinerary_helper.py`:
- **`load_itinerary_prompt() -> dict`**: Loads the prompt template from JSON
- **`validate_inputs(destination, budget, travellers, days) -> tuple`**: Validates user inputs
- **`build_itinerary_prompt(destination, budget, travellers, days) -> str`**: Builds the complete prompt for the API

## Requirements

Core dependencies:
- `streamlit` - Web UI framework
- `google-generativeai` - Google Gemini API client
- `python-dotenv` - Environment variable management
- `pyyaml` - YAML configuration parsing

See `requirements.txt` for the complete list of dependencies.

## Error Handling

The application includes:
- Input validation for all user inputs
- API error handling with user-friendly error messages
- File not found checks for configuration and prompt files
- JSON parsing error handling

## Tips for Better Itineraries

1. **Be Specific**: Provide detailed destination names rather than generic locations
2. **Realistic Budgets**: Ensure budget and trip duration are reasonable for the destination
3. **Clear Preferences**: Specify traveler type (families, couples, solo travelers) in the destination if relevant
4. **Trip Duration**: Longer trips allow for better planning with more activities

## Troubleshooting

### "Prompt file not found" error
- Ensure `utils/prompts/itinerary_prompt.json` exists
- Check file path and permissions

### "Gemini API key not provided" error
- Verify `.env` file contains `GEMINI_API_KEY=your_key`
- Ensure the API key is valid and has proper permissions

### "Input validation failed" error
- Check that all fields are properly filled
- Ensure budget level is a valid option
- Verify traveler count and days are positive integers

## License

This project is part of the GenAI Learning Yard series.

## Author

Created as a demonstration of AI-powered travel planning using Google Gemini API.

## APP
![alt text](image.png)
