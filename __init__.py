"""
NJFT: Nested JSON to Flattened TOON Converter

A tool to convert complex, nested JSON into a token-efficient, flat TOON format.
"""
import json
from .converter import convert_json_to_toon

__version__ = "0.1.0"

def encode(json_input):
    """
    Converts a JSON string or file path into the TOON format.

    Args:
        json_input (str): A JSON string or a file path to a .json file.

    Returns:
        str: The converted TOON string.
    """
    return convert_json_to_toon(json_input)