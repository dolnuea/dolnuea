from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

DECK = """0|the fool|✧|beginnings · trust|leave room for a good surprise.
I|the magician|∞|skill · intent|start with what’s already on your desk.
II|the high priestess|☽|intuition · silence|listen for the thought you keep interrupting.
III|the empress|♀|care · creation|give a small idea a little sunlight.
IV|the emperor|♈|structure · order|a clear boundary can make room to play.
V|the hierophant|⚿|learning · ritual|ask someone how they learned their craft.
VI|the lovers|♡|connection · choice|make time for someone who gets your weird.
VII|the chariot|☸|direction · will|pick a destination before picking up speed.
VIII|strength|♌|courage · patience|try a softer touch today.
IX|the hermit|✶|solitude · insight|take a walk without headphones.
X|wheel of fortune|☸|change · cycles|leave a little space in your plans.
XI|justice|⚖|balance · truth|give yourself a fair hearing, too.
XII|the hanged man|♆|pause · perspective|sleep on the question.
XIII|death|⚘|endings · renewal|let an old version of you retire.
XIV|temperance|⚗|balance · blending|find a pace you can keep.
XV|the devil|♑|desire · habits|notice what keeps pulling you back.
XVI|the tower|ϟ|release · change|keep what still feels true.
XVII|the star|☆|hope · renewal|make a wish. write down the first step.
XVIII|the moon|☾|intuition · dreams|let your eyes adjust to the dark.
XIX|the sun|☀|joy · clarity|let a good thing be simple.
XX|judgement|♇|reflection · calling|what would you choose again?
XXI|the world|◎|completion · wholeness|take a moment to admire what you finished.""".splitlines()


def draw(day):
    # Match the preview's seeded shuffle, one rotation per 22 days.
    cycle, index = divmod((day - date(1970, 1, 1)).days, len(DECK))
    seed = cycle + 719
    cards = DECK.copy()
    for i in range(len(cards) - 1, 0, -1):
        seed = (seed * 1664525 + 1013904223) % 2**32
        j = seed % (i + 1)
        cards[i], cards[j] = cards[j], cards[i]
    return cards[index].split("|")


def render(day):
    num, name, symbol, keys, verse = draw(day)
    rays = "".join(
        f'<path transform="rotate({i*7.5} 110 145)" d="M110 89V{79 if i%2 else 69}"/>'
        for i in range(48)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 510 460">
<title>{name} — {keys} — {verse}</title>
<rect width="510" height="460" rx="16" fill="#140f20"/>
<g transform="translate(145 8)">
<defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#100a24"/><stop offset=".65" stop-color="#815690"/><stop offset="1" stop-color="#f6b4b8"/></linearGradient><pattern id="waves" width="38" height="9" patternUnits="userSpaceOnUse"><path d="M0 4Q9 0 19 4T38 4" stroke="#ab8cca" fill="none"/></pattern></defs>
<rect x="2" y="2" width="216" height="350" rx="10" fill="#171024" stroke="#ebd6b5" stroke-width="2"/>
<g stroke="#dcbca8" fill="none"><rect x="9" y="9" width="202" height="336" rx="6"/><path d="M17 304V128a93 93 0 0 1 186 0V304Z" fill="url(#sky)"/><circle cx="110" cy="145" r="78"/><circle cx="110" cy="145" r="53"/>{rays}</g>
<g text-anchor="middle" fill="#ffe7c4" font-family="Georgia"><text x="110" y="28" >{num}</text><text x="28" y="44" font-size="24">✧</text><text x="192" y="44" font-size="24">✧</text><text id="symbol" x="110" y="171" font-size="78" font-family="Segoe UI Symbol,DejaVu Sans,sans-serif">{symbol}</text></g>
<path d="M18 208L46 180 89 237 118 219 140 228 187 174 202 197V304H18Z" fill="#443058"/>
<path d="M18 184L65 225 110 248 166 218 202 191V304H18Z" fill="#211532"/>
<path d="M18 249H202V303H18Z" fill="url(#waves)"/>
<path d="M98 250H122L114 256 137 262 120 266 144 276 102 281 157 290 73 299 103 290 65 282 99 275 80 268 105 261 91 258Z" fill="#ffd8ba" opacity=".68"/>
<text x="110" y="330" fill="#ffe6ca" font-family="Georgia" font-size="13" letter-spacing="2" text-anchor="middle" >{name.upper()}</text>
</g>
<g text-anchor="middle" fill="#e1c1fc">
<text x="255" y="390" font-family="monospace" font-size="15" letter-spacing="2">{keys}</text>
<text x="255" y="418" font-family="Georgia,serif" font-style="italic" font-size="17">{verse}</text>
<text x="255" y="444" font-family="monospace" font-size="12">{day:%B %d, %Y} · new york</text>
</g></svg>"""


if __name__ == "__main__":
    today = datetime.now(ZoneInfo("America/New_York")).date()
    Path("tarot.svg").write_bytes(render(today).encode("utf8"))
