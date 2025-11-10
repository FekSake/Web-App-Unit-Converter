from flask import Flask, render_template, request

app = Flask(__name__)

# Length conversion factors (base unit: meter)
LENGTH_FACTORS = {
    'millimeter': 0.001,
    'centimeter': 0.01,
    'meter': 1,
    'kilometer': 1000,
    'inch': 0.0254,
    'foot': 0.3048,
    'yard': 0.9144,
    'mile': 1609.344
}

# Weight conversion factors (base unit: gram)
WEIGHT_FACTORS = {
    'milligram': 0.001,
    'gram': 1,
    'kilogram': 1000,
    'ounce': 28.3495,
    'pound': 453.592
}


def convertLength(value, from_unit, to_unit):
    if from_unit == to_unit:
        return value
    
    value_in_meters = value * LENGTH_FACTORS[from_unit]

    result = value_in_meters / LENGTH_FACTORS[to_unit]
    
    return result


def convertWeight(value, from_unit, to_unit):
    if from_unit == to_unit:
        return value
    
    value_in_grams = value * WEIGHT_FACTORS[from_unit]
    
    result = value_in_grams / WEIGHT_FACTORS[to_unit]
    
    return result


def convertTemparature(value, from_unit, to_unit):
    if from_unit == to_unit:
        return value

    if from_unit == 'celsius':
        if to_unit == 'fahrenheit':
            return (value * 9/5) + 32
        elif to_unit == 'kelvin':
            return value + 273.15
    
    elif from_unit == 'fahrenheit':
        if to_unit == 'celsius':
            return (value - 32) * 5/9
        elif to_unit == 'kelvin':
            return (value - 32) * 5/9 + 273.15
    
    elif from_unit == 'kelvin':
        if to_unit == 'celsius':
            return value - 273.15
        elif to_unit == 'fahrenheit':
            return (value - 273.15) * 9/5 + 32
    
    return value


def fromatResult(value):

    formatted = f"{value:.6f}"

    formatted = formatted.rstrip('0').rstrip('.')
    
    return float(formatted)


def validateInput(value, category, from_unit, to_unit):
    if value is None or value == '':
        return False, "Please enter a valid number", None
    
    if not category:
        return False, "All fields are required", None
    
    if not from_unit or not to_unit:
        return False, "All fields are required", None

    try:
        numeric_value = float(value)
    except (ValueError, TypeError):
        return False, "Please enter a valid number", None

    valid_units = {
        'length': list(LENGTH_FACTORS.keys()),
        'weight': list(WEIGHT_FACTORS.keys()),
        'temperature': ['celsius', 'fahrenheit', 'kelvin']
    }
    
    if category not in valid_units:
        return False, "Invalid conversion category", None
    
    if from_unit not in valid_units[category]:
        return False, "Invalid unit selected", None
    
    if to_unit not in valid_units[category]:
        return False, "Invalid unit selected", None
    
    return True, None, numeric_value


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/convert', methods=['POST'])
def convert():
    category = request.form.get('category')
    value = request.form.get('value')
    from_unit = request.form.get('from_unit')
    to_unit = request.form.get('to_unit')
    
    is_valid, error_message, numeric_value = validateInput(value, category, from_unit, to_unit)
    
    if not is_valid:
        return render_template('index.html', error=error_message, 
                             category=category, value=value, 
                             from_unit=from_unit, to_unit=to_unit)
    
    try:
        if category == 'length':
            converted_value = convertLength(numeric_value, from_unit, to_unit)
        elif category == 'weight':
            converted_value = convertWeight(numeric_value, from_unit, to_unit)
        elif category == 'temperature':
            converted_value = convertTemparature(numeric_value, from_unit, to_unit)
        else:
            return render_template('index.html', error="Invalid conversion category",
                                 category=category, value=value,
                                 from_unit=from_unit, to_unit=to_unit)
        
        formatted_value = fromatResult(converted_value)
        
        result = {
            'category': category,
            'original_value': numeric_value,
            'from_unit': from_unit,
            'to_unit': to_unit,
            'converted_value': formatted_value
        }
        
        return render_template('index.html', result=result,
                             category=category, value=value,
                             from_unit=from_unit, to_unit=to_unit)
    
    except KeyError:
        return render_template('index.html', error="Invalid unit selected",
                             category=category, value=value,
                             from_unit=from_unit, to_unit=to_unit)
    
    except Exception as e:
        return render_template('index.html', error=f"An error occurred: {str(e)}",
                             category=category, value=value,
                             from_unit=from_unit, to_unit=to_unit)


if __name__ == '__main__':
    app.run(debug=True)
