# Solar Direct Drive Freezer - Engineering Design Tutor

An interactive web application that uses ChatGPT as an engineering professor to guide you through designing a Solar Direct Drive Freezer with Integrated Ice Bank.

## Features

- Interactive chat interface with ChatGPT
- Custom engineering tutor persona specialized in refrigeration and solar systems
- Step-by-step guidance through 8 design modules
- Clean, modern UI with conversation history
- Reset functionality to start fresh

## Prerequisites

- Node.js (version 16 or higher)
- OpenAI API key (get one at https://platform.openai.com/)

## Installation

1. Install dependencies:
```bash
npm install
```

2. Create a `.env` file in the root directory:
```bash
cp .env.example .env
```

3. Edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=your_actual_api_key_here
PORT=3000
```

## Running the Application

Start the server:
```bash
npm start
```

The application will be available at `http://localhost:3000`

## Usage

1. Open your browser and navigate to `http://localhost:3000`
2. Type "Let's begin" or ask any question to start your tutorial
3. Follow the tutor's guidance through the 8 design modules
4. Use the "Reset Conversation" button to start over at any time

## Design Modules

1. **System Requirements** - Define specifications and constraints
2. **Heat Load Analysis** - Calculate thermal loads
3. **Thermal Storage Design** - Size the ice bank
4. **Refrigeration Cycle Analysis** - Analyze thermodynamic cycle
5. **Compressor Sizing** - Select appropriate compressor
6. **Solar PV Design** - Size the photovoltaic array
7. **Dynamic System Behavior** - Model transient performance
8. **Validation** - Verify design calculations

## Project Structure

```
.
├── server.js           # Node.js/Express backend
├── public/
│   ├── index.html      # Frontend HTML
│   ├── styles.css      # Styling
│   └── app.js          # Frontend JavaScript
├── package.json        # Dependencies
├── .env                # Configuration (not in git)
├── .env.example        # Configuration template
└── README.md           # This file
```

## Technologies Used

- **Backend**: Node.js, Express
- **Frontend**: Vanilla JavaScript, HTML5, CSS3
- **AI**: OpenAI GPT-4 API
- **Environment**: dotenv for configuration

## Notes

- The tutor uses GPT-4 for better technical accuracy
- Conversation history is maintained during the session
- All calculations should be performed by hand first as per the learning methodology
- The system prompt is configured to provide step-by-step guidance

## API Costs

This application uses OpenAI's API. Be aware that each message sent and received counts toward your API usage. GPT-4 costs vary, so check OpenAI's current pricing.

## License

ISC
