# Walking Character Animation - Exercise 1

## Overview
This program creates an animated walking character using pygame and a sprite sheet. The character animates when you press the left or right arrow keys.

## Features Implemented

### Core Requirements ✓
1. **Sprite Sheet Loading**: Loads `spritesheet.png` with walk cycle frames
2. **Frame Definition**: Defines rectangles for each frame in the walk cycle
3. **Timer-based Animation**: Uses delta time to advance frames every 0.12 seconds
4. **Key-based Animation**: Only animates when arrow keys are pressed
5. **Moving Character**: Character moves horizontally while animating

### Bonus Challenge ✓
- **Left Arrow Support**: Character can move left and right
- **Sprite Flipping**: Sprite automatically flips to face the correct direction using `pygame.transform.flip()`

## How to Run

```bash
python excerise1.py
```

## Controls
- **RIGHT ARROW**: Move character right
- **LEFT ARROW**: Move character left
- **ESC**: Quit the program

## Configuration

### Adjusting Sprite Sheet Dimensions
If your sprite sheet has different dimensions, modify these values in [`excerise1.py`](excerise1.py):

```python
FRAME_WIDTH = 32   # Width of each frame in pixels
FRAME_HEIGHT = 32  # Height of each frame in pixels
total_frames = 4   # Number of frames in the walk cycle
```

### Adjusting Animation Speed
To change how fast the animation plays:

```python
ANIMATION_SPEED = 0.12  # Lower = faster, Higher = slower (in seconds)
```

### Adjusting Movement Speed
To change how fast the character moves:

```python
character_speed = 200  # pixels per second
```

## How It Works

1. **Sprite Sheet Loading**: The program loads the sprite sheet image
2. **Frame Extraction**: Each frame is defined as a rectangle on the sprite sheet
3. **Delta Time**: Uses `dt` (delta time) for smooth, frame-rate independent animation
4. **Animation Timer**: Accumulates time and advances frames at regular intervals
5. **Conditional Animation**: Only updates frames when arrow keys are pressed
6. **Sprite Flipping**: Uses `pygame.transform.flip()` to mirror the sprite for left movement

## Sprite Sheet Layout

The program assumes frames are arranged **horizontally** in the sprite sheet:

```
[Frame 0][Frame 1][Frame 2][Frame 3]
```

If your sprite sheet has a different layout (e.g., vertical or grid), you'll need to adjust the frame rectangle calculations in the code.

## Debug Information

The program displays real-time debug information:
- Character position (x, y)
- Current animation frame
- Facing direction
- Movement state

## Tips for Finding Sprite Sheets

- **OpenGameArt.org**: Free game assets including sprite sheets
- **Kenney.nl**: High-quality free game assets
- **itch.io**: Many free and paid sprite sheets

Look for sprite sheets with:
- At least 4 frames for smooth walking animation
- Clear frame boundaries
- Transparent backgrounds (PNG format)

## Next Steps

This exercise prepares you for **Micro-Game 1: "Moving Square"** by teaching:
- Sprite animation techniques
- Delta time for smooth movement
- Input handling
- Frame-based animation timing

Enjoy animating your character! 🎮
