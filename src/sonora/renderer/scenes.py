from __future__ import annotations

ROMANCE_SCENE = r'''
                 .       *             .
          *              .      .            
                 .-""""-.                    
              .-'  .  .  '-.                 
             /   .       .   \       *        
            |       .-.       |               
            |      (   )      |               
             \      `-'      /                
              '-.         .-'                 
                 '-------'                    
       .                         .            
              (\_/ )       ( \_/)
              ( •ᴗ•)  ♡   (•ᴗ• )
              / >           < \               
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
             OUR LITTLE UNIVERSE
'''

RACCOON_DUCK_FRAMES = [
r"""
       (\_/)
       (o.o)       <( quack? )
       /| |\          /|\
      /_| |_ \       / | \
    ---------------------------
          ROUND 1  -  STAREDOWN
""",
r"""
       (\_/)
      (ง'̀-'́)ง       <( •̀ᴖ•́)>
       /| |\           /|\
      /_| |_ \        / | \
    ---------------------------
           ROUND 2  -  FIGHT!
""",
r"""
       (\_/)
      ( x.x )   *POW*   <(o_o)>
       /| |\      ✦       /|\
      /_| |_ \          / | \
    ---------------------------
             ROUND 3  -  BONK
""",
r"""
       (\_/)
       (o.o)       <( •ᴗ• )>
       /| |\          /|\
      /_| |_ \       / | \
    ---------------------------
             FRIENDSHIP? MAYBE.
""",
]

TERMINAL_RAIN = r"""
      .       .          .       .       .
   .       .      .          .        .
       .       .       .          .
  .       .        .       .          .
       .       .       .        .     
  ______________________________________
       SONORA // TERMINAL UNIVERSE
       listening to the quiet between
  ______________________________________
"""


def get_scene(name: str, frame: int = 0) -> str:
    if name == "Romance":
        return ROMANCE_SCENE.strip("\n")
    if name == "Raccoon vs Duck":
        return RACCOON_DUCK_FRAMES[frame % len(RACCOON_DUCK_FRAMES)].strip("\n")
    if name == "Terminal Rain":
        return TERMINAL_RAIN.strip("\n")
    return ROMANCE_SCENE.strip("\n")
