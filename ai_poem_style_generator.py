"""AI Poem Style Generator."""
import random

BANKS={
 "rain":{"nouns":["monsoon","puddle","thunder","rainbow","river"],"verbs":["dances","whispers","falls","sings"],"adj":["silver","gentle","wild","quiet"]},
 "stars":{"nouns":["moonlight","comet","galaxy","twilight","orbit"],"verbs":["glimmers","drifts","burns","waits"],"adj":["distant","golden","silent","endless"]},
 "courage":{"nouns":["mountain","flame","journey","dawn","storm"],"verbs":["rises","stands","climbs","endures"],"adj":["brave","steady","fearless","bright"]},
}
RHYMES=[("light","bright"),("sky","high"),("sea","free"),("rain","again"),("fire","higher"),("dream","stream")]

def bank(theme): return BANKS.get(theme.lower(),BANKS["stars"])

def haiku(theme,rng):
    b=bank(theme)
    return [f"{rng.choice(b['adj'])} {rng.choice(b['nouns'])} {rng.choice(b['verbs'])}",  # ~5
            f"the {rng.choice(b['nouns'])} {rng.choice(b['verbs'])} through {rng.choice(b['adj'])} night",  # ~7
            f"{rng.choice(b['nouns'])} {rng.choice(b['verbs'])} soft"]  # ~5

def rhyming(theme,rng):
    b=bank(theme); lines=[]
    for a,c in rng.sample(RHYMES,2):
        lines.append(f"I chase the {rng.choice(b['adj'])} {rng.choice(b['nouns'])} in the {a}")
        lines.append(f"And every heart around me feels {c}")
    return lines

def free_verse(theme,rng):
    b=bank(theme)
    return [f"{rng.choice(b['adj']).capitalize()} {rng.choice(b['nouns'])},",
            f"you {rng.choice(b['verbs'])} when no one is watching,",
            f"and the {rng.choice(b['nouns'])} remembers",
            f"how {rng.choice(b['adj'])} we once were."]

def main():
    rng=random.Random(42)
    for theme in ("rain","stars","courage"):
        print(f"\n--- {theme.title()} : Haiku ---"); print("\n".join(haiku(theme,rng)))
        print(f"--- {theme.title()} : Rhyming ---"); print("\n".join(rhyming(theme,rng)))
        print(f"--- {theme.title()} : Free Verse ---"); print("\n".join(free_verse(theme,rng)))

if __name__=="__main__":
    main()
