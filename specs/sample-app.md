# Glitch Hunter (Spec-Compliance: 1.0)

## Main Menu
The system is failing. Can you restore the core?
- Current Energy: {energy}
- Errors Detected: {glitch_count}

[Enter System](goto:game_loop)
[Settings](goto:settings)

## Game Loop
The screen is flickering...
> Warning: Critical data loss imminent!

[Fix Glitch](call:fix_glitch;goto:result)
[Ignore Error](call:increase_glitch;goto:game_loop)

## Result
Operation Complete.
- Final Score: {score}

[Restart](goto:main_menu)
