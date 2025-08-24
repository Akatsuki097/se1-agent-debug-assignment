import json
import math
import logging
import re
from typing import Any
from dataclasses import dataclass

logger = logging.getLogger(__name__)

_TEMPS = {
    "paris": 18.0,
    "london": 17.0,
    "dhaka": 31.0,
    "amsterdam": 19.5,
    "new york": 22.0
}


_EXCHANGE_RATES = {
    "USD_EUR": 0.93,
    "EUR_USD": 1.07
}

@dataclass
class ToolError:
    message: str
    details: Any = None

def safe_eval(expr: str) -> float:
    logger.info(f"Evaluating expression: {expr}")
    try:

        expr = expr.lower().strip()
        logger.debug(f"Cleaned expression: {expr}")

        question_phrases = [
            "what is", "calculate", "compute", "eval", "evaluate",
            "what's", "how much is", "solve", "find", "the value of"
        ]
        for phrase in question_phrases:
            expr = expr.replace(phrase, "")
        
        expr = expr.strip().rstrip("?")
        logger.debug(f"After removing question phrases: {expr}")
        

        if "% of" in expr:
            logger.debug("Detected percentage operation")
            parts = expr.split("% of")
            if len(parts) == 2:
                percentage_str = parts[0].strip()
                number_str = parts[1].strip()
                
                # Extract numbers from strings
                percentage = extract_number(percentage_str)
                number = extract_number(number_str)
                logger.debug(f"Percentage: {percentage}, Number: {number}")
                
                if percentage is not None and number is not None:
                    result = (percentage * number)/ 100.0
                    logger.info(f"Percentage calculation result: {result}")
                    return result
        

        math_expr = extract_math_expression(expr)
        logger.debug(f"Extracted math expression: {math_expr}")
        
        if not math_expr:
            raise ValueError("No mathematical expression found")
            

        allowed_chars = set("0123456789.+-*/() ")
        if not all(c in allowed_chars for c in math_expr):
            raise ValueError("Invalid characters in expression")
            
        result = eval(math_expr, {"__builtins__": None}, {"math": math})
        logger.info(f"Evaluation result: {result}")
        return result
    
    except Exception as e:
        logger.error(f"Evaluation error: {e}")
        raise ValueError(f"Could not evaluate expression: {expr}")

def extract_number(s: str) -> float:
    logger.debug(f"Extracting number from: {s}")
    cleaned = re.sub(r"[^\d\.\-]", "", s)
    try:
        result = float(cleaned) if cleaned else None
        logger.debug(f"Extracted number: {result}")
        return result
    except ValueError:
        logger.warning(f"Could not extract number from: {s}")
        return None

def extract_math_expression(s: str) -> str:
    logger.debug(f"Extracting math expression from: {s}")
    patterns = [
        r"(\d+\.?\d*\s*[+\-*/]\s*\d+\.?\d*)",  # Basic operations
        r"(\d+\.?\d*\s*%\s*of\s*\d+\.?\d*)",   # Percentage of
        r"(\d+\.?\d*\s*plus\s*\d+\.?\d*)",     # Word operations
        r"(\d+\.?\d*\s*add\s*\d+\.?\d*)",
        r"(\d+\.?\d*\s*minus\s*\d+\.?\d*)",
        r"(\d+\.?\d*\s*times\s*\d+\.?\d*)",
        r"(\d+\.?\d*\s*multiplied by\s*\d+\.?\d*)",
        r"(\d+\.?\d*\s*divided by\s*\d+\.?\d*)",
    ]
    
    for pattern in patterns:
        match = re.search(pattern, s, re.IGNORECASE)
        if match:
            expr = match.group(1)
            expr = (expr.replace("plus", "+")
                    .replace("add", "+")
                    .replace("minus", "-")
                    .replace("times", "*")
                    .replace("multiplied by", "*")
                    .replace("divided by", "/"))
            logger.debug(f"Matched pattern {pattern}, extracted: {expr}")
            return expr
            
    math_chars = re.findall(r"[\d\.+\-*/()]", s)
    result = "".join(math_chars) if math_chars else s
    logger.debug(f"Fallback extraction result: {result}")
    return result

def evaluate(expr: str) -> str:
    logger.info(f"Evaluating: {expr}")
    try:
        result = safe_eval(expr)
        logger.info(f"Evaluation complete: {result}")
        return result
    except Exception as e:
        error_msg = f"Calculation error: {e}"
        logger.error(error_msg)
        return error_msg

def temp(city: str) -> str:
    logger.info(f"Getting temperature for city: {city}")
    try:
        temperature = _TEMPS.get(city.lower().strip(), 20.0)
        result = f"{temperature}°C"
        logger.info(f"Temperature result: {result}")
        return result
    except Exception as e:
        error_msg = f"Temperature service error: {e}"
        logger.error(error_msg)
        return error_msg

def kb_lookup(q: str) -> str:
    logger.info(f"KB lookup for: {q}")
    try:
        with open("data/kb.json", "r") as f:
            data = json.load(f)
        
        for entry in data.get("entries", []):
            if q.lower() in entry.get("name", "").lower():
                result = entry.get("summary", "No summary available")
                logger.info(f"KB lookup result: {result}")
                return result
                
        result = "No information found"
        logger.info(result)
        return result
    except Exception as e:
        error_msg = f"KB lookup error: {e}"
        logger.error(error_msg)
        return error_msg

def convert_currency(amount: float, from_curr: str, to_curr: str) -> str:
    logger.info(f"Converting {amount} {from_curr} to {to_curr}")
    try:
        rate_key = f"{from_curr.upper()}_{to_curr.upper()}"
        rate = _EXCHANGE_RATES.get(rate_key)
        
        if not rate:
            error_msg = f"Conversion rate not available for {from_curr} to {to_curr}"
            logger.error(error_msg)
            return error_msg
            
        converted = amount * rate
        result = f"{converted:.2f} {to_curr.upper()}"
        logger.info(f"Currency conversion result: {result}")
        return result
    except Exception as e:
        error_msg = f"Currency conversion error: {e}"
        logger.error(error_msg)
        return error_msg