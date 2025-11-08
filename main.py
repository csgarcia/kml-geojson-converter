from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import os
import json
from xml.dom import minidom
from fastapi.middleware.cors import CORSMiddleware

from kml2geojson.main import convert

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

KML_FILE_PATH = "zones.kml"

@app.get("/convert")
def get_kml_to_geojson():
    if not os.path.exists(KML_FILE_PATH):
        raise HTTPException(status_code=404, detail="KML file not found")
    
    # Crear carpeta temporal de salida
    output_dir = "tmp_geojson"
    os.makedirs(output_dir, exist_ok=True)

    # Convertir
    convert(KML_FILE_PATH, output_dir)

    geojson_files = [f for f in os.listdir(output_dir) if f.endswith('.geojson')]
    if not geojson_files:
        raise HTTPException(status_code=500, detail="No GeoJSON files generated")
    
    geojson_path = os.path.join(output_dir, geojson_files[0])

    with open(geojson_path, 'r', encoding='utf-8') as geojson_file:
        geojson_data = json.load(geojson_file)

    # Limpiar carpeta temporal
    # for f in os.listdir(output_dir):
    #     os.remove(os.path.join(output_dir, f))
    # os.rmdir(output_dir)

    return JSONResponse(content=geojson_data)

