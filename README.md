# ClashRoyale-DeckMaker-v1
A Python-based Clash Royale deck generator that creates balanced war decks using a player's card collection from the official Clash Royale API.

## Description

This is a Python command-line tool that connects to the official **Clash Royale API** to automatically build an optimized 8-card deck for any player. Given a player tag, the tool:

- Fetches the player's full card collection and basic account info (name, trophies) from the Clash Royale API.
- Cross-references each owned card against a local card database (`cards_roles.json`) that classifies every card by strategic role (win condition, tank, tank killer, splash, building, spell type, etc.), elixir cost, and rarity.
- Filters out cards that are significantly under-leveled compared to the player's best cards, so the deck doesn't rely on weak cards.
- Selects 8 cards in priority order — first filling **required** roles (a win condition, a tank killer, etc.), then **preferred** roles, then filler/cycle cards, with a final fail-safe pass to guarantee a full deck — while keeping the deck's average elixir cost in a competitive range (roughly 2.6–4.5).
- Prints the resulting deck, showing each card's level, primary role, and the deck's overall average elixir cost.

### Why these technologies
- **Python** — quick to write and read, with everything needed for a script-style tool like this, no extra framework required.
- **`requests`** — the standard, simple way to make HTTP calls to the Clash Royale REST API.
- **`python-dotenv`** — keeps the private API key out of source code by loading it from a local `.env` file, which is excluded from version control via `.gitignore`.
- **A hand-built JSON database containing all 120+ Clash Royale cards and their strategic classifications. (`cards_roles.json`)** — the Clash Royale API doesn't classify cards by strategic role or deck-building fit, so a hand-built JSON "database" was the simplest way to add that missing layer of game knowledge without standing up a real database.

## Development Process

This project was designed and implemented from scratch as a personal learning project. Rather than following a tutorial or copying an existing deck-building algorithm, I incrementally built the system myself — starting from simple API requests and gradually adding features such as role-based deck construction, level normalization, elixir balancing, card classification, and champion restrictions. The final design evolved through multiple iterations of testing, debugging, and refining the underlying logic.

### Challenges faced
- Manually researching and classifying every card into primary/secondary roles inside `cards_roles.json`.
- Designing a deck-building algorithm that balances several competing role requirements (win condition, tank killer, splash, spells, etc.) inside a fixed 8-card limit.
- Normalizing card levels across rarities (common, rare, epic, legendary, champion all use different level scales) using the `rarity_offset` system.
- Keeping the average elixir cost in a usable range while still satisfying every role requirement.

### Planned features
- Generate all 4 war decks.
- Support future card mechanics such as Evolutions and additional Champion-like slots.
- Compare generated decks with RoyaleAPI meta decks.
- Build a web interface.
- Introduce scoring to improve deck synergy.

## What I Learned

Building this project helped me understand:

- Working with REST APIs and authentication.
- Managing secrets using environment variables.
- Organizing game data using JSON.
- Designing algorithms under multiple constraints.
- Using Git and GitHub for version control.
- Structuring larger Python programs into reusable functions.

## Installation

### Prerequisites
- Python 3.12+. If you're on an older version (Python 3.10+), either upgrade Python or change those inner quotes to single quotes.
- A Clash Royale API key from the [Clash Royale Developer Portal](https://developer.clashroyale.com/).

### Steps
1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. Install the dependencies:
   ```bash
   pip install requests python-dotenv
   ```
3. Create a `.env` file in the project root with your API key:
   ```
   MY_KEY=your_api_key_here
   ```
4. Get an API key:
   - Register/log in at the [Clash Royale Developer Portal](https://developer.clashroyale.com/).
   - Create a new key, and add your current public IP address under "Allowed IPs".
   - Note: Clash Royale API keys only work from whitelisted IPs. If your IP changes (different network, new device, hosting provider, etc.), you'll need to update the key's allowed IPs in the portal.

## Usage
1. Run the script:
   ```bash
   python main.py
   ```
2. When prompted, enter a Clash Royale player tag, with or without the `#` (e.g. `#ABC123XY` or `ABC123XY`).
3. The script will:
   - Fetch and display the player's name and trophy count.
   - Pull the player's full card collection.
   - Build and print a recommended 8-card deck — each card listed with its level and role, plus the deck's average elixir cost.

---
## Example Output

```text
Name: PlayerName
Trophies: 7500

The deck is:
Level 15 Hog Rider       role --> win_condition
Level 16 Valkyrie        role --> mini_tank
Level 16 Fireball        role --> big_spell
Level 14 Zap             role --> small_spell
Level 15 Musketeer       role --> air_target
Level 15 Bats            role --> cycle
Level 14 Goblins         role --> swarm
Level 14 Inferno Tower   role --> tank_killer

Average Elixir: 3.3
```
