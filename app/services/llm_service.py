from google import genai
import os
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
async def generate_itinerary(destination_data: dict, num_days: int, preferences: str):
    prompt = f"""
    Plan a {num_days}-day trip itinerary for this destination.
    Destination data: {destination_data}
    Traveller preferences: {preferences}
    Give a day-wise plan (Hinglish tone) covering must-see spots, food,
    approximate daily budget, and best time of day for each activity."""
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )
    return response.text

async def generate_packing_list(destination_data: dict, season: str, trip_type: str):
    prompt = f"""
    Destination data: {destination_data}
    Season of travel: {season}
    Trip type: {trip_type}
    Suggest a practical packing list, grouped into categories
    (clothing, documents, gadgets, health/safety), in 2-3 short sections.
    """
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )
    return response.text