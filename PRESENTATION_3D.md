# nanochat 3D Presentation

An interactive 3D presentation showcasing the nanochat project architecture, training pipeline, and features using Three.js.

![nanochat 3D Presentation](dev/nanochat.png)

## Overview

This 3D presentation provides an immersive, visual walkthrough of the nanochat project - a full-stack ChatGPT implementation that can be trained for ~$100. The presentation features:

- **Interactive 3D Scene** with animated pipeline stages
- **7 Sections** covering the complete nanochat workflow
- **Smooth Camera Transitions** between sections
- **Particle Effects** and dynamic lighting
- **Keyboard & Mouse Controls** for navigation

## Quick Start

### 1. Install Dependencies

```bash
# Install pip if not already installed
python3 -m pip install --upgrade pip --user

# Install required packages
python3 -m pip install fastapi uvicorn --user
```

### 2. Start the Presentation Server

```bash
python3 -m scripts.presentation_server
```

The server will start at `http://localhost:8001`

### 3. Open in Browser

Navigate to `http://localhost:8001` in your web browser to view the 3D presentation.

## Navigation Controls

### Mouse Controls
- **Move Mouse**: Interactive camera movement follows your cursor
- **Hover**: Subtle parallax effect

### Keyboard Controls
- **Arrow Right / Space**: Next section
- **Arrow Left**: Previous section
- **R**: Reset camera to overview

### Button Controls
- **Next →**: Advance to next section
- **← Previous**: Go to previous section
- **Reset View**: Return to overview (Section 1)

## Presentation Sections

### Section 1: Overview
Introduction to nanochat with key features and statistics

### Section 2: Tokenizer
Custom Rust-based BPE tokenizer for efficient text encoding

### Section 3: Base Training
Pretraining phase on 38B tokens from FineWeb dataset

### Section 4: Midtraining
Domain adaptation with curated high-quality datasets

### Section 5: SFT (Supervised Fine-Tuning)
Chat alignment using SmolTalk dataset

### Section 6: RL (Reinforcement Learning)
Policy optimization for improved reasoning

### Section 7: Inference & Deployment
Production-ready serving with FastAPI and web UI

## Technical Details

### Frontend
- **Three.js** (r128): 3D rendering engine
- **WebGL**: Hardware-accelerated graphics
- **Vanilla JavaScript**: No framework dependencies
- **Responsive Design**: Works on all screen sizes

### Backend
- **FastAPI**: Modern Python web framework
- **Uvicorn**: ASGI server
- **Static File Serving**: HTML and assets

### 3D Scene Features
- **Animated Pipeline Stages**: 6 rotating cubes representing each stage
- **Central Sphere**: Pulsing sphere representing the LLM model
- **2000 Particles**: Ambient particle system with additive blending
- **Dynamic Lighting**: Two point lights orbiting the scene
- **Fog Effect**: Depth perception enhancement
- **Wireframe Overlays**: Technical aesthetic

## File Structure

```
/vercel/sandbox/
├── presentation_3d.html          # Main 3D presentation HTML
├── scripts/
│   └── presentation_server.py    # FastAPI server
└── PRESENTATION_3D.md            # This file
```

## Customization

### Modify Sections

Edit the `sections` array in `presentation_3d.html`:

```javascript
const sections = [
    {
        title: "Your Section",
        camera: { x: 0, y: 5, z: 15 },
        info: `<h1>Your Content</h1>...`
    },
    // ... more sections
];
```

### Adjust Colors

Modify the `stageData` array to change pipeline stage colors:

```javascript
const stageData = [
    { name: 'Stage', color: 0x667eea, position: [x, y, z] },
    // ... more stages
];
```

### Change Server Port

Edit `scripts/presentation_server.py`:

```python
uvicorn.run(
    app,
    host="0.0.0.0",
    port=8001,  # Change this
    log_level="info"
)
```

## Performance

- **Particle Count**: 2000 (adjustable for performance)
- **Animation Frame Rate**: 60 FPS target
- **WebGL Rendering**: Hardware accelerated
- **Memory Usage**: ~50-100MB typical

## Browser Compatibility

- ✅ Chrome/Chromium (Recommended)
- ✅ Firefox
- ✅ Safari
- ✅ Edge
- ⚠️ Requires WebGL support

## Troubleshooting

### Server Won't Start

```bash
# Check if port 8001 is already in use
lsof -i :8001

# Kill existing process if needed
kill -9 <PID>
```

### 3D Scene Not Rendering

- Ensure WebGL is enabled in your browser
- Check browser console for errors
- Try a different browser
- Update graphics drivers

### Performance Issues

- Reduce particle count in `presentation_3d.html`
- Lower animation complexity
- Close other browser tabs
- Use a more powerful GPU

## Development

### Local Testing

```bash
# Start server
python3 -m scripts.presentation_server

# In another terminal, test endpoints
curl http://localhost:8001/health
curl http://localhost:8001/
```

### Adding New Features

1. Edit `presentation_3d.html` for frontend changes
2. Edit `scripts/presentation_server.py` for backend changes
3. Test in browser
4. Commit changes

## Credits

- **nanochat**: Andrej Karpathy
- **Three.js**: Three.js Authors
- **3D Presentation**: Created for nanochat project

## License

MIT License - Same as nanochat project

## Links

- [nanochat Repository](https://github.com/karpathy/nanochat)
- [Three.js Documentation](https://threejs.org/docs/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)

---

**Enjoy exploring nanochat in 3D!** 🚀✨
