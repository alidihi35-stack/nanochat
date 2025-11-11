"""
3D Presentation Server for nanochat

Serves the interactive 3D presentation showcasing nanochat's architecture and features.
"""

import os
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
import uvicorn

app = FastAPI(title="nanochat 3D Presentation")

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.parent

@app.get("/")
async def root():
    """Serve the 3D presentation HTML"""
    presentation_path = PROJECT_ROOT / "presentation_3d.html"
    if presentation_path.exists():
        return FileResponse(presentation_path)
    return HTMLResponse(content="<h1>Presentation file not found</h1>", status_code=404)

@app.get("/logo.svg")
async def logo():
    """Serve the nanochat logo"""
    logo_path = PROJECT_ROOT / "nanochat" / "logo.svg"
    if logo_path.exists():
        return FileResponse(logo_path, media_type="image/svg+xml")
    # Fallback to PNG if SVG not found
    logo_png = PROJECT_ROOT / "dev" / "nanochat.png"
    if logo_png.exists():
        return FileResponse(logo_png, media_type="image/png")
    return HTMLResponse(content="<h1>Logo not found</h1>", status_code=404)

@app.get("/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "nanochat 3D Presentation",
        "version": "1.0.0"
    }

def main():
    """Run the presentation server"""
    print("=" * 60)
    print("🚀 nanochat 3D Presentation Server")
    print("=" * 60)
    print(f"📁 Project root: {PROJECT_ROOT}")
    print(f"🌐 Server starting at: http://localhost:8001")
    print("=" * 60)
    print("\n✨ Navigate to http://localhost:8001 to view the 3D presentation")
    print("🎮 Controls:")
    print("   - Arrow Keys / Space: Navigate sections")
    print("   - Mouse: Interactive camera movement")
    print("   - R: Reset camera view")
    print("   - Buttons: Previous/Next/Reset")
    print("\n" + "=" * 60 + "\n")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8001,
        log_level="info"
    )

if __name__ == "__main__":
    main()
