from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from configs.settings import DEV_MODE
from workflows.menu_workflow import generate_menu
from workflows.menu_engineering_workflow import process_menu_engineering_file

from agents.cuisine_agent import suggest_dishes
from rag.pipelines.rag_pipeline import run_rag
from configs.gemini_client import gemini_client

import time
import pandas as pd
from io import BytesIO


app = FastAPI()

print("SERVER FILE LOADED:", __file__)
# -------------------------------
# Enable CORS (for Next.js frontend)
# -------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------------------
# Static images for menu
# -------------------------------

app.mount(
    "/images",
    StaticFiles(directory="localimages"),
    name="images"
)


# -------------------------------
# Request model for dish suggestion
# -------------------------------

class RestaurantRequest(BaseModel):
    restaurantName: str
    details: str
    cuisine: str


# -------------------------------
# Endpoint: Suggest 20 dishes
# -------------------------------

@app.post("/suggest-dishes")
def get_dishes(data: RestaurantRequest):

    # simulate AI processing delay in DEV mode
    if DEV_MODE:
        print("DEV MODE: Simulating dish recommendation generation...")
        time.sleep(10)

    if DEV_MODE:
        dishes = [
            "Harees",
            "Machboos",
            "Thareed",
            "Luqaimat",
            "Khameer",
            "Balaleet",
            "Aseeda",
            "Madrouba",
            "Ghuzi",
            "Saloona",
            "Markouka",
            "Batheeth",
            "Khubz Jabab",
            "Khubz Regag",
            "Farni",
            "Samak Mashwi",
            "Shuwaa",
            "Khabeesa",
            "Mhammar",
            "Jasheed"
        ]
    else:
        dishes = suggest_dishes(data.cuisine)

    return {
        "dishes": dishes
    }


# -------------------------------
# Request model for final menu
# -------------------------------

class MenuRequest(BaseModel):
    dishes: list[str]


# -------------------------------
# Endpoint: Generate final menu
# -------------------------------

@app.post("/generate-menu")
def generate_menu_api(data: MenuRequest):

    dishes = data.dishes

    if len(dishes) != 10:
        return {
            "error": "Exactly 10 dishes required"
        }

    result = generate_menu(dishes)

    return {
        "menu": result
    }


# -------------------------------
# RAG Request model
# -------------------------------

class RagRequest(BaseModel):
    question: str


# -------------------------------
# Endpoint: RAG Chat
# -------------------------------

@app.post("/ask-rag")
def ask_rag(data: RagRequest):

    question = data.question

    prompt = f"""
You are a senior restaurant AI consultant named Neo.

Answer the user's question with practical, actionable advice.

Focus on:
- menu engineering
- pricing strategy
- cost control
- profitability
- customer behavior
- upselling and promotions


Rules:
- Do NOT use markdown formatting
- Do NOT use *, ** , any special characters .
- Use plain text only
- Keep answers clean and professional

Be concise, structured, and business-focused.Keep the response short and clear. Do not over-explain unless the user requests.
Be friendly and polite . Maintain the conversation flow as an expert assistant.

Question:
{question}
"""

    response = gemini_client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return {
        "answer": response.text
    }
# -------------------------------
# Endpoint: Menu Engineering Upload
# -------------------------------

@app.post("/analyze-menu-engineering")
async def analyze_menu_engineering(
    file: UploadFile = File(...)
):
    """
    Upload Excel file
    → Validate structure
    → Run full menu engineering workflow
    → Generate Gemini AI insights
    → Return executive dashboard JSON
    """

    # -----------------------------------
    # Validate file type
    # -----------------------------------

    if not file.filename.endswith(".xlsx"):
        return {
            "status": "error",
            "message": "Only .xlsx files are supported"
        }

    try:
        # -----------------------------------
        # Read uploaded Excel file
        # -----------------------------------

        contents = await file.read()
        df = pd.read_excel(BytesIO(contents))

        # -----------------------------------
        # Required columns validation
        # -----------------------------------

        required_columns = [
            "Menu Item Name",
            "Number Sold",
            "Item Cost",
            "Item Price"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:
            return {
                "status": "error",
                "message": f"Missing required columns: {', '.join(missing_columns)}"
            }

        # -----------------------------------
        # Save temporary file
        # because workflow expects file_path
        # -----------------------------------

        temp_file_path = f"temp_{file.filename}"

        df.to_excel(temp_file_path, index=False)

        # -----------------------------------
        # Run full workflow
        # IMPORTANT:
        # correct function name
        # -----------------------------------

        dashboard_response = process_menu_engineering_file(
            temp_file_path
        )

        return dashboard_response

    except Exception as e:
        print("MENU ENGINEERING ERROR:", str(e))

        return {
            "status": "error",
            "message": str(e)
        }

# -------------------------------
# Health check
# -------------------------------

@app.get("/")
def home():
    return {
        "status": "Menu AI Backend Running"
    }