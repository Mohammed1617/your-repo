from fastapi import FastAPI
from typing import List, Optional
from pydantic import BaseModel

app = FastAPI()

class CustomizedView(BaseModel):
    name: str
    filter: str
    fields: Optional[List[str]] = []
    is_default: bool = False
    is_persist: bool = False

customized_view_data = {
    "one_letter_peptide": {"name": "One Letter Peptide", "filter": "search", "fields": None, "is_default": True},
    "taxonomic_group": {"name": "Taxonomic Group", "filter": "dropdown", "fields": ["All", "XYZ"], "is_default": False},
    "similarity_score": {"name": "Similarity Score", "filter": "slider", "fields": [], "is_default": False, "is_persist": False}
}

@app.get("/customized-view")
def get_customized_view():
    return customized_view_data
