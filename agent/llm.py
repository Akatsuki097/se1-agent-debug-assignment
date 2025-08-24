import json
import random
import logging
import re
from typing import Dict, Any, List
from .models import LLMResponse, ToolCall

logger = logging.getLogger(__name__)

def call_llm(prompt: str) -> LLMResponse:
    logger.info(f"Received prompt: {prompt}")
    p = prompt.lower()
    
    ops = ["+", "-", "*", "/", "%", "add", "plus", "minus", "times", "multiplied", "divided"]

    if "weather" in p or "temperature" in p:
        logger.info("Detected weather/temperature query")
        cities = extract_cities(p)
        logger.info(f"Extracted cities: {cities}")
        if cities:
            tool_calls = [ToolCall("weather", {"city": city}) for city in cities]
            logger.info(f"Generated weather tool calls: {tool_calls}")
            return LLMResponse("", tool_calls)

    elif any(op in p for op in ops):
        logger.info("Detected calculation query")
        return LLMResponse("", [ToolCall("calc", {"expr": prompt})])

    elif "who is" in p:
        logger.info("Detected knowledge base query")
        name_match = re.search(r"who is (.+?)(?:\?|$)", p, re.IGNORECASE)
        if name_match:
            name = name_match.group(1).strip()
            logger.info(f"Extracted name for KB lookup: {name}")
            return LLMResponse("", [ToolCall("kb", {"q": name})])
        
    elif any(curr in p for curr in ["usd", "eur", "gbp", "dollar", "euro", "pound"]):
        logger.info("Detected currency query")
        result = handle_currency_query(p)
        if result.tool_calls:
            logger.info(f"Generated currency tool call: {result.tool_calls}")
            return result
    
    if "ada lovelace" in p:
        logger.info("Returning direct answer for Ada Lovelace")
        return LLMResponse("Ada Lovelace was a 19th-century mathematician and early computing pioneer.", [])
    
    logger.info("Returning generic direct answer")
    return LLMResponse("I think you are asking about: " + prompt[:60], [])

def extract_cities(prompt: str) -> list:
    logger.debug(f"Extracting cities from: {prompt}")
    cities = ["paris", "london", "dhaka", "amsterdam", "new york"]
    found_cities = []
    
    for city in cities:
        if city in prompt:
            found_cities.append(city)
    
    logger.debug(f"Found cities: {found_cities}")
    return found_cities

def handle_currency_query(prompt: str) -> LLMResponse:
    logger.debug(f"Handling currency query: {prompt}")

    parts = prompt.split()
    try:
        amount = None
        for part in parts:
            try:
                amount = float(part)
                break
            except ValueError:
                continue
        
        if amount is None:
            logger.warning("No amount found in currency query")
            return LLMResponse("", [])

        from_curr = None
        to_curr = None
        
        currency_map = {
            "usd": "usd", "dollar": "usd", "dollars": "usd",
            "eur": "eur", "euro": "eur", "euros": "eur",
        }
        
        for part in parts:
            if part in currency_map:
                if from_curr is None:
                    from_curr = currency_map[part]
                else:
                    to_curr = currency_map[part]
                    break
        
        if from_curr and not to_curr:
            to_curr = "eur" if from_curr == "usd" else "usd"
            
        if from_curr and to_curr:
            logger.info(f"Currency conversion: {amount} {from_curr} to {to_curr}")
            return LLMResponse("", [ToolCall("currency", {
                "amount": amount,
                "from_curr": from_curr,
                "to_curr": to_curr
            })])
            
        logger.warning("Could not determine currencies for conversion")
        return LLMResponse("", [])
    except Exception as e:
        logger.error(f"Currency query error: {e}")
        return LLMResponse("", [])