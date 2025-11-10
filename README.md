# Unit Converter Web Application

A simple and elegant web-based unit converter built with Flask. Convert between different units of length, weight, and temperature with an intuitive interface.

This is a roadmap.sh project https://roadmap.sh/projects/unit-converter

## Features

- **Length Conversion**: Convert between millimeters, centimeters, meters, kilometers, inches, feet, yards, and miles
- **Weight Conversion**: Convert between milligrams, grams, kilograms, ounces, and pounds
- **Temperature Conversion**: Convert between Celsius, Fahrenheit, and Kelvin
- **User-Friendly Interface**: Clean, responsive design with gradient styling
- **Input Validation**: Comprehensive validation with helpful error messages
- **Form Persistence**: Input values are preserved after conversion for easy adjustments

## Requirements

- Python 3.7 or higher
- Flask 2.0 or higher

## Installation

1. Clone or download this repository

2. Install the required dependencies:
```bash
pip install flask
```

## Usage

1. Start the Flask development server:
```bash
python main.py
```

2. Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

3. Select a conversion category (Length, Weight, or Temperature)

4. Enter the value you want to convert

5. Select the source unit and target unit

6. Click "Convert" to see the result

## Project Structure

```
unit-converter/
├── main.py                 # Flask application with conversion logic
├── templates/
│   └── index.html         # HTML template with embedded CSS
└── README.md              # This file
```

## Conversion Details

### Length Conversions
All length conversions use the meter as the base unit. Supported units:
- Millimeter (mm)
- Centimeter (cm)
- Meter (m)
- Kilometer (km)
- Inch (in)
- Foot (ft)
- Yard (yd)
- Mile (mi)

### Weight Conversions
All weight conversions use the gram as the base unit. Supported units:
- Milligram (mg)
- Gram (g)
- Kilogram (kg)
- Ounce (oz)
- Pound (lb)

### Temperature Conversions
Temperature conversions use direct formulas between units:
- Celsius (°C)
- Fahrenheit (°F)
- Kelvin (K)

## Technical Details

- **Framework**: Flask (Python web framework)
- **Template Engine**: Jinja2 (included with Flask)
- **Styling**: Embedded CSS with gradient design
- **Precision**: Results formatted to up to 6 decimal places with trailing zeros removed
- **Error Handling**: Comprehensive validation and error messages

## Development

To run the application in debug mode (enabled by default):
```bash
python main.py
```
