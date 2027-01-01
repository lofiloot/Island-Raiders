# Island Raiders

© 2026 Lo-fi Loot. All rights reserved. Personal, non-commercial play only. See the [proprietary licence](LICENSE).

A single-player side-scrolling strategy game for mobile and desktop browsers. Everything runs from index.html, with original Canvas graphics and synthesized sound effects. No network calls or account required to play.

Download the raw HTML file in GitHub and open it in a browser, or serve the folder over HTTP. For local development run `python -m http.server 8787 --bind 127.0.0.1` and visit http://127.0.0.1:8787/. Landscape gives the best view. Save persistence depends on browser storage and the file or site address. Keep the same address between visits. Saves include settlement progress, not mid-battle positions. The earlier prototype save is imported once if available.

## First expedition

Choose a race. Walk right to the portal with your four free soldiers. Gold only comes from raids. Enter and follow just behind the front line. The commander cannot attack and can be killed. The army advances a short distance ahead of you. Break depots to send carriers, then cover their return to the portal. Taking the enemy keep ends the raid and pays a bonus. Retreat or defeat preserves only gold already delivered. Soldiers recover between battles.

Every third raid victory brings an invasion. Prepare at home before visiting the portal. Kill the attackers or hold your keep for three minutes. Retreat leaves the invasion pending. Defensive battles pay no gold. Victory increases the next hidden enemy budget by 20%, defeat reduces it by 20% with an 80 gold floor, and retreat leaves it unchanged. Enemy armies spend gold using the same prices and racial modifiers as the player. The Warlord, Architect, Marksman, General, Horde and Engineer favour different purchases.

## Controls

| Action | Touch | Desktop |
| --- | --- | --- |
| Walk | Hold left or right | A/D or arrows, left Shift to sprint |
| Interact | Gold button | E or Space |
| Advance, hold, follow, charge, retreat, regroup | Orders wheel | 1 through 6 |
| Cycle line, shield wall, rush, protect | Formation button | F |
| Assign siege target | Tap enemy | Click enemy |
| Zoom | Pinch | Wheel |
| Pause, help and new campaign | Menu | Escape |

## Settlement

New campaigns start with a Keep and Infantry barracks. The portal stays on the right. Use **Build** (B) to buy a Range (45 gold), Forge (60), Workshop (80) or defences. Walk, tap the ground or tap the island strip to position the preview. Green means the site is clear. Choose **Place** to pay and start construction. The purple shore is reserved for invading troops. Use **Build → Rearrange** to move any structure for free or assign archers to towers. Stand beside a defence to remove it from Build without a refund.

Visit Infantry to recruit melee troops, the Range for archers and the Workshop for siege equipment. Older campaigns keep their facilities and defences. Each invasion uses the saved layout. All structures return at full health after victory, defeat or retreat.

The forge improves troop health and damage. Guard shields intercept arrows, swords counter spears and braced spears punish charges. Formation order is automatic. Use Shield wall to improve blocking or Protect to surround the commander.

Builders erect up to seven defences. Use Tower crew in Rearrange to assign existing archers. Empty archer towers cannot shoot. Watchtowers reveal enemy composition. Trenches slow attackers, spikes retaliate and walls block movement. Gates admit allies.

Rams break structures. Ladders and siege towers let nearby infantry bypass walls. Mantlets absorb missiles. Ballista bolts pierce troops. Catapults and trebuchets throw rocks with splash damage, including friendly fire, and cannot fire inside their minimum range. Equipment comes with a dedicated operator and moves slowly.

## Testing

With Python Playwright and /usr/bin/chromium installed, start the local server described above and run `python test_game.py`. It uses a temporary browser profile and simulated campaign battles.
